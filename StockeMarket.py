import threading
import random
import time

# -------------------------------
# Base Class: Stock
# -------------------------------
class Stock:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self.running = True   # Flag to stop thread
        self.thread = threading.Thread(target=self.track_price)

    def start(self):
        self.thread.start()

    def stop(self):
        self.running = False

    def track_price(self):
        while self.running:
            # Generate random price update
            change = random.uniform(-5, 5)
            self.price += change
            self.price = round(self.price, 2)

            print(f"{self.name} Price: ₹{self.price}")

            # Print alert
            if self.price > 200:
                print(f"🔔 ALERT: {self.name} price crossed ₹200!")
            elif self.price < 100:
                print(f"⚠ ALERT: {self.name} price below ₹100!")

            time.sleep(2)


# -------------------------------
# Stock Manager Class
# -------------------------------
class StockManager:
    def __init__(self):
        self.stocks = []

    def add_stock(self, stock):
        self.stocks.append(stock)

    def start_monitoring(self):
        print("Starting stock monitoring...\n")
        for stock in self.stocks:
            stock.start()

    def stop_monitoring(self):
        print("\nStopping stock monitoring...")
        for stock in self.stocks:
            stock.stop()

        for stock in self.stocks:
            stock.thread.join()

        print("All stock threads stopped gracefully.")


# -------------------------------
# Main Execution
# -------------------------------
if __name__ == "__main__":
    # Create stock objects
    stock1 = Stock("TATA", 150)
    stock2 = Stock("INFY", 180)
    stock3 = Stock("RELIANCE", 220)

    # Create manager
    manager = StockManager()
    manager.add_stock(stock1)
    manager.add_stock(stock2)
    manager.add_stock(stock3)

    # Start monitoring
    manager.start_monitoring()

    # Let tracking run for some time
    time.sleep(10)

    # Stop monitoring
    manager.stop_monitoring()
