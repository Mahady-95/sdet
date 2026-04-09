"""3. Design Pattern (Must for Interview)
Singleton Example"""

class Singleton:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            print("Working")
            cls._instance = super.__new__(cls)
        return cls._instance