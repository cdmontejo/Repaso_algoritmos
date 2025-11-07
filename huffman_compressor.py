import heapq
from collections import Counter

class HuffmanCompressor:
    
    class Node:
        def __init__(self, char, freq):
            self.char = char
            self.freq = freq
            self.left = None
            self.right = None
        
        def __lt__(self, other):
            return self.freq < other.freq
    
    def build_tree(self, text):
        if not text:
            return None
        
        frequency = Counter(text)
        heap = [self.Node(char, freq) for char, freq in frequency.items()]
        heapq.heapify(heap)
        
        while len(heap) > 1:
            left = heapq.heappop(heap)
            right = heapq.heappop(heap)
            
            merged = self.Node(None, left.freq + right.freq)
            merged.left = left
            merged.right = right
            
            heapq.heappush(heap, merged)
        
        return heap[0] if heap else None
    
    def build_codes(self, root):
        codes = {}
        
        def traverse(node, code):
            if node:
                if node.char is not None:
                    codes[node.char] = code
                traverse(node.left, code + '0')
                traverse(node.right, code + '1')
        
        traverse(root, '')
        return codes
    
    def compress(self, text):
        if not text:
            return bytearray(), {}
        
        root = self.build_tree(text)
        codes = self.build_codes(root)
        
        compressed_bits = ''.join(codes[char] for char in text)
        
        compressed_bytes = bytearray()
        for i in range(0, len(compressed_bits), 8):
            byte = compressed_bits[i:i+8]
            if len(byte) < 8:
                byte = byte.ljust(8, '0') 
            compressed_bytes.append(int(byte, 2))
        
        return compressed_bytes, codes
    
    def decompress(self, compressed_bytes, codes, original_length):
        reverse_codes = {v: k for k, v in codes.items()}
        
        bits = ''.join(format(byte, '08b') for byte in compressed_bytes)
        
        decoded = []
        current_code = ""
        
        for bit in bits:
            current_code += bit
            if current_code in reverse_codes:
                decoded.append(reverse_codes[current_code])
                current_code = ""
                if len(decoded) == original_length:
                    break
        
        return ''.join(decoded)
    
    def calculate_size(self, data):
        if isinstance(data, str):
            return len(data.encode('utf-8'))
        elif isinstance(data, (bytes, bytearray)):
            return len(data)
        return 0
    
    def perform_compression(self, message):
        print("\n--- COMPRESIÓN HUFFMAN ---")
        original_size = self.calculate_size(message)
        print(f"Tamaño original: {original_size} bytes")
        
        compressed_bytes, codes = self.compress(message)
        compressed_size = self.calculate_size(compressed_bytes)
        
        print(f"Tamaño comprimido: {compressed_size} bytes")
        print(f"Códigos Huffman: {codes}")
        
        if original_size > 0:
            compression_ratio = (1 - compressed_size / original_size) * 100
            print(f"Ratio de compresión: {compression_ratio:.2f}%")
        
        decompressed = self.decompress(
            compressed_bytes, codes, len(message)
        )
        print(f"Descompresión verificada: {decompressed == message}")
        
        return compressed_bytes, original_size, compressed_size