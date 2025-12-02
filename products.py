def main():
    """
    Product Price Calculation Including VAT (15%)
    """
    
    # 1. List of products with their prices
    products = [
        {"name": "Product 1", "price": 10.0},
        {"name": "Product 2", "price": 20.0},
        {"name": "Product 3", "price": 30.0},
        {"name": "Product 4", "price": 40.0},
        {"name": "Product 5", "price": 50.0}
    ]
    
    # 2. Tax rate (15%)
    TAX_RATE = 0.15
    
    print("=" * 40)
    print("Product Price Calculation Including Tax")
    print("=" * 40)
    
    while True:
        # 3. Display product list
        print("\n" + "=" * 30)
        print("Available Products:")
        print("=" * 30)
        
        for i, product in enumerate(products, start=1):
            print(f"{i} - {product['name']}")
        
        print("=" * 30)
        
        # 4. Receive user choice
        try:
            choice = input("Enter the number: ")
            
            # Convert input to a number
            choice_num = int(choice)
            
            # 5. Validate the number
            if 1 <= choice_num <= len(products):
                selected_product = products[choice_num - 1]
                original_price = selected_product['price']
                
                # 6. Calculate price including tax
                tax_amount = original_price * TAX_RATE
                final_price = original_price + tax_amount
                
                # 7. Display the result
                print(f"Price of the product including tax: {final_price:.2f}")
                
                # 8. Ask about another operation
                print("\n" + "-" * 30)
                another = input("Do you want to choose another product? (yes/no): ")
                
                if another.lower() in ['no', 'n']:
                    print("\nThank you for using the program!")
                    break
                else:
                    continue
                    
            else:
                # 9. Error message for out-of-range number
                print(f"Error: The number {choice_num} is invalid!")
                print("Please choose a number between 1 and 5 only.")
                print("_" * 30)
                
        except ValueError:
            # 10. Error message for non-numeric input
            print("Error: You must enter a valid number!")
            print("Example: 1 or 2 or 3 or 4 or 5")
            print("_" * 30)
        except Exception as e:
            # Handle any unexpected errors
            print(f"An error occurred: {e}")
            print("Please try again.")
            print("_" * 30)

# Run the program
if __name__ == "__main__":
    main()