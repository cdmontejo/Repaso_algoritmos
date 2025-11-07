class RLECompressor:
    
    def compress(self, text):
        if not text:
            return ""
        
        compressed = []
        count = 1
        current_char = text[0]
        
        for i in range(1, len(text)):
            if text[i] == current_char and count < 255: 
                count += 1
            else:
                if count == 1:
                    compressed.append(current_char)
                else:
                    compressed.append(f"[{count}]{current_char}")
                current_char = text[i]
                count = 1
        
        if count == 1:
            compressed.append(current_char)
        else:
            compressed.append(f"[{count}]{current_char}")
        
        return ''.join(compressed)
    
    def calculate_size(self, text):
        return len(text.encode('utf-8'))
    
    def perform_compression(self, message):
        print("\n--- COMPRESIÓN RLE ---")
        original_size = self.calculate_size(message)
        print(f"Tamaño original: {original_size} bytes")
        
        compressed = self.compress(message)
        compressed_size = self.calculate_size(compressed)
        
        print(f"Texto comprimido: {compressed}")
        print(f"Tamaño comprimido: {compressed_size} bytes")
        
        if original_size > 0:
            compression_ratio = (1 - compressed_size / original_size) * 100
            print(f"Ratio de compresión: {compression_ratio:.2f}%")
        
        return compressed, original_size, compressed_size