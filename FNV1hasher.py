class FNV1Hasher:
    
    def __init__(self):
        self.FNV_OFFSET_BASIS = 2166136261
        self.FNV_PRIME = 16777619
        self.MOD = 2**32
    
    def hash(self, message):
        if isinstance(message, str):
            message = message.encode('utf-8')
        
        hash_value = self.FNV_OFFSET_BASIS
        
        for byte in message:
            hash_value = (hash_value * self.FNV_PRIME) % self.MOD
            hash_value = hash_value ^ byte
        
        return format(hash_value, '08x')
    
    def calculate_hash(self, message):
        print("\n--- HASHING FNV-1 ---")
        print(f"Mensaje original: {message}")
        
        hash_value = self.hash(message)
        print(f"Hash FNV-1 generado: {hash_value}")
        
        return hash_value