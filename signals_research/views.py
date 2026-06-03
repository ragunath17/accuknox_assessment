import time
import threading
from django.http import HttpResponse
from django.db import transaction
from .models import TestModel

def test_signals_view(request):
    # QUESTION 2 PROOF: Track the thread ID of the View
    current_thread_id = threading.get_ident()
    print(f"Execution STARTED on Thread ID: {current_thread_id}")
    start_time = time.time()

    try:
        # QUESTION 3 PROOF: Wrap inside an atomic database transaction block
        with transaction.atomic():
            print("Attempting to save TestModel instance inside transaction...")
            obj = TestModel.objects.create(name="Transaction Test Object")
            print("Database object created. Signal has executed synchronously.")
            
            print("Simulating an unexpected application crash here...")
            raise RuntimeError("Forced rollback error after signal execution.")
            
    except RuntimeError as e:
        print(f"Caught expected exception: '{e}' -> Transaction has ROLLED BACK.")

    end_time = time.time()
    execution_duration = end_time - start_time
    
    exists_in_db = TestModel.objects.filter(name="Transaction Test Object").exists()
    status_msg = "ROLLED BACK (Signals share transaction)" if not exists_in_db else "SAVED (Failed Proof)"
    
    print(f"Does object exist in DB? {exists_in_db} -> Status: {status_msg}")
    print(f"Execution FINISHED. Total duration: {execution_duration:.2f} seconds.\n")

    return HttpResponse(
        f"<h3>Signals Question 2 & 3 Proof Executed!</h3>"
        f"<p>Execution Thread ID: {current_thread_id}</p>"
        f"<p>Database Rollback Verification: <b>{status_msg}</b></p>"
        f"<p>Check your terminal window logs to see the verification values.</p>"
    )