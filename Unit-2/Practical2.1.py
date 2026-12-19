# Question: 2.1 - Helper module (save as billing_utils.py)
# Gunjan_Rokade_10537

GST_RATE = 0.18
 
 
def discount_rate(amount):
    """Tiered discount based on cart amount."""
    if amount >= 5000:
        return 0.15
    if amount >= 2000:
        return 0.10
    if amount >= 1000:
        return 0.05
    return 0.0
 
 
def calc_gst(amount):
    return round(amount * GST_RATE, 2)
 
 
def check_stock(inventory, code, qty):
    return code in inventory and inventory[code]["stock"] >= qty


 