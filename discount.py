# week3_assignment

def calculate_discount(price, discount_percent):
    """Returns the final price after discount, only if discount is >= 20%."""
    if discount_percent >= 20:
        return price - (price * discount_percent / 100)
    else:
        return price

def main():
    #  user input
    price = float(input("Enter the original price: "))
    discount = float(input("Enter the discount percentage: "))
    
    # final price
    final_price = calculate_discount(price, discount)
    
    # Determine message
    if discount >= 20:
        print("Discount applied.")
    else:
        print("Discount not applied.")
    
    print("Final price is:", final_price)

if __name__ == "__main__":
    main()
