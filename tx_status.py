def check_tx_status(confirmations):
    if confirmations == 0: return "Pending"
    if confirmations >= 1: return "Confirmed"
    return "Failed"

print(f"Transaction status: {check_tx_status(5)}")
