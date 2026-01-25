prices = [20.11, 30.22, 40.33, 50.44, 60.55, 70.66, 80.77,90.88, 100.99, 110.10, 120.21, 130.32,
          140.43, 150.54, 160.65, 170.76, 180.87, 190.98, 200.09, 210.20, 220.31, 230.42, 240.53, 
          250.64, 260.75, 270.86, 280.97, 290.08,300.19, 310.30, 320.41, 330.52, 340.63, 350.74, 
          360.85, 370.96, 380.07, 390.18, 400.29, 410.40, 420.51, 430.62, 440.73, 450.84]

discounted_prices = []

print("Total nuber of prices: ", len(prices))

print("Applying a 10% discount to the following prices:")
for price in prices:
    discounted_price = price * 0.9  # Apply a 10% discount
    discounted_prices.append(discounted_price)
    print(f"Original Price: ${price:.2f}, Discounted Price: ${discounted_price:.2f}")