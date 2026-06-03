import time
import threading
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import TestModel

@receiver(post_save, sender=TestModel)
def my_sync_signal_receiver(sender, instance, **kwargs):
    # QUESTION 2 PROOF: Get the thread ID running inside the signal
    signal_thread_id = threading.get_ident()
    
    print(f"Signal Receiver running on Thread ID: {signal_thread_id}")
    print("Signal Processing heavy synchronous task...")
    time.sleep(5)  
    print("Signal Synchronous signal processing complete.")