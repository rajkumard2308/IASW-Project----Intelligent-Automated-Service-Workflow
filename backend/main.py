from fastapi import FastAPI, UploadFile, File, Form
from backend.graph.workflow import build_workflow
from backend.services.filenet_mock import save_file
from backend.services.rps_mock import update_rps
from backend.db.database import SessionLocal, engine
from backend.db.models import Base, Request
from backend.utils.logger import logger
from sqlalchemy import and_
from sqlalchemy import text
from backend.schemas.decision_schema import ApproveRequest,RejectRequest

Base.metadata.create_all(bind=engine)

app = FastAPI(title="IASW Backend")

workflow = build_workflow()

# 🔹 Root endpoint (prevents 404 on /)
@app.get("/")
def root():
    return {
        "message": "IASW Backend Running",
        "docs": "/docs",
        "health": "/health"
    }


# 🔹 Health check endpoint
@app.get("/health")
def health_check():
    db = SessionLocal()

    try:
        db.execute(text("SELECT 1"))   # ✅ FIX
        db_status = "connected"
    except Exception as e:
        db_status = f"failed: {str(e)}"

    return {
        "status": "healthy",
        "service": "IASW Backend",
        "database": db_status
    }

@app.post("/submit")
async def submit_request(
    customer_id: str = Form(...),
    old_name: str = Form(...),
    new_name: str = Form(...),
    file: UploadFile = File(...)
):
    db = SessionLocal()

    # CHECK DUPLICATE
    existing = db.query(Request).filter(
        and_(
            Request.customer_id == customer_id,
            Request.old_name == old_name,
            Request.new_name == new_name,
            Request.status.in_(["AI_VERIFIED_PENDING_HUMAN", "APPROVED"])
        )
    ).first()

    if existing:
        return {
            "error": "Duplicate request already exists",
            "existing_request_id": existing.id,
            "status": existing.status
        }
    logger.info("New Request Received")

    file_path = save_file(file)

    state = {
        "customer_id": customer_id,
        "old_name": old_name,
        "new_name": new_name,
        "file_path": file_path
    }

    result = workflow.invoke(state)

    db = SessionLocal()

    db_obj = Request(
        customer_id=customer_id,
        change_type="LEGAL_NAME",
        old_name=old_name,
        new_name=new_name,

        extracted_old_name=result["extracted_old_name"],
        extracted_new_name=result["extracted_new_name"],

        confidence_old_name=result["confidence_old_name"],
        confidence_new_name=result["confidence_new_name"],
        document_authenticity=result["document_authenticity"],
        forgery_flag=result["forgery_flag"],

        overall_confidence=result["overall_confidence"],

        status=result["status"],
        filenet_reference=file_path
    )

    db.add(db_obj)
    db.commit()

    return result


@app.get("/pending")
def get_pending():
    db = SessionLocal()
    return db.query(Request).all()


@app.post("/approve/{request_id}")
def approve_request(request_id: int,payload: ApproveRequest):
    db = SessionLocal()
    req = db.query(Request).get(request_id)

    if req.status != "AI_VERIFIED_PENDING_HUMAN":
        raise Exception("Invalid state transition")

    # Only here RPS is triggered
    update_rps({
        "customer_id": req.customer_id,
        "new_name": req.new_name
    })

    req.status = "APPROVED"
    req.checker_decision = "APPROVED"
    req.checker_comments = payload.comments

    db.commit()

    return {"message": "Approved successfully"}

@app.post("/reject/{request_id}")
def reject_request(request_id: int, payload: RejectRequest):
    db = SessionLocal()
    req = db.query(Request).get(request_id)

    if not req:
        raise Exception("Request not found")

    if req.status != "AI_VERIFIED_PENDING_HUMAN":
        raise Exception("Invalid state transition")

    # ❗ enforce mandatory comment
    if not payload.comments.strip():
        raise Exception("Rejection must include comments")

    req.status = "REJECTED"
    req.checker_decision = "REJECTED"
    req.checker_comments = payload.comments

    db.commit()

    return {
        "message": "Request rejected",
        "reason": payload.comments
    }