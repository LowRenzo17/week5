class Smartphone:
    """Base class representing a generic smartphone"""
    
    def __init__(self, brand, model, storage, battery_capacity):
        # Public attributes
        self.brand = brand
        self.model = model
        
        # Protected attributes (indicated by single underscore)
        self._storage = storage  # in GB
        self._battery_capacity = battery_capacity  # in mAh
        self._battery_level = 100  # percentage
        
        # Private attributes (indicated by double underscore)
        self.__os_version = "1.0"  # operating system version
        
    # Public methods
    def make_call(self, number):
        """Make a phone call to the specified number"""
        if self._battery_level <= 0:
            print("Cannot make call. Battery is dead.")
            return False
        
        print(f"Calling {number}...")
        self._drain_battery(2)
        return True
    
    def send_message(self, number, message):
        """Send a text message to the specified number"""
        if self._battery_level <= 0:
            print("Cannot send message. Battery is dead.")
            return False
        if len(message) > 160:
            print("Message too long. Please limit to 160 characters.")
            return False
            
        print(f"Sending message to {number}: {message}")
        self._drain_battery(1)
        return True
    
    def check_battery(self):
        """Check the current battery level"""
        return f"Battery level: {self._battery_level}%"
    
    def charge(self, minutes):
        """Charge the phone for specified minutes"""
        charge_amount = minutes * 0.5  # 0.5% per minute
        self._battery_level = min(100, self._battery_level + charge_amount)
        print(f"Charged for {minutes} minutes. {self.check_battery()}")
    
    # Protected method
    def _drain_battery(self, amount):
        """Reduce battery level by specified amount"""
        self._battery_level = max(0, self._battery_level - amount)
        if self._battery_level <= 0:
            print("Battery is dead. Please charge your phone.")
    
    # Private method
    def __update_os(self, new_version):
        """Update the operating system version"""
        self.__os_version = new_version
        print(f"OS updated to version {new_version}")
    
    # Getter for private attribute
    def get_os_version(self):
        return self.__os_version
    
    # Setter for private attribute with validation
    def set_os_version(self, new_version):
        if new_version > self.__os_version:
            self.__update_os(new_version)
        else:
            print(f"New version {new_version} is not newer than current version {self.__os_version}")
    
    def __str__(self):
        return f"{self.brand} {self.model} with {self._storage}GB storage"


# Inheritance example - GamingPhone specializes Smartphone
class GamingPhone(Smartphone):
    """A specialized smartphone optimized for gaming"""
    
    def __init__(self, brand, model, storage, battery_capacity, gpu_model, cooling_system):
        super().__init__(brand, model, storage, battery_capacity)
        self.gpu_model = gpu_model
        self.cooling_system = cooling_system
        self._temperature = 35  # in Celsius
    
    # Method overriding - polymorphism
    def make_call(self, number):
        """Override make_call to include temperature check"""
        if self._temperature > 45:
            print("Phone too hot. Cool down before making calls.")
            return False
        return super().make_call(number)
    
    # New method specific to GamingPhone
    def play_game(self, game_name, intensity=5):
        """Play a game with specified intensity (1-10)"""
        if self._battery_level <= 0:
            print("Cannot play game. Battery is dead.")
            return False
        
        print(f"Playing {game_name} at intensity level {intensity}")
        self._drain_battery(intensity * 2)
        self._temperature += intensity * 1.5
        print(f"Temperature is now {self._temperature}°C")
        
        if self._temperature > 50:
            print("Overheating! Cooling system activated.")
            self._activate_cooling()
        
        return True
    
    def _activate_cooling(self):
        """Activate the cooling system"""
        self._temperature = max(35, self._temperature - 15)
        print(f"Cooling system activated. Temperature now: {self._temperature}°C")
    
    def __str__(self):
        return f"{super().__str__()} with {self.gpu_model} GPU and {self.cooling_system} cooling"


# Demonstration
if __name__ == "__main__":
    print("=== Regular Smartphone ===")
    my_phone = Smartphone("Apple", "iPhone 14", 128, 3200)
    print(my_phone)
    print(my_phone.check_battery())
    my_phone.make_call("555-1234")
    my_phone.send_message("555-5678", "Hello there!")
    print(my_phone.check_battery())
    
    print("\n=== Gaming Phone ===")
    gaming_phone = GamingPhone("ASUS", "ROG Phone 6", 256, 6000, "Adreno 730", "vapor chamber")
    print(gaming_phone)
    gaming_phone.play_game("Genshin Impact", 8)
    gaming_phone.play_game("Call of Duty Mobile", 9)
    print(gaming_phone.check_battery())
    
    # Demonstrate encapsulation
    print("\n=== Encapsulation Demo ===")
    print(f"OS Version: {my_phone.get_os_version()}")
    my_phone.set_os_version("1.5")  # Valid update
    my_phone.set_os_version("1.2")  # Invalid (downgrade not allowed)
    
    # Try to access private attribute directly (will not work as intended)
    # my_phone.__os_version = "2.0"  # This would create a new attribute, not modify the private one
    print(f"OS Version after attempted direct access: {my_phone.get_os_version()}")