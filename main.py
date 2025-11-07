from FNV1hasher import FNV1Hasher
from rle_compressor import RLECompressor
from huffman_compressor import HuffmanCompressor

class ConsoleApp:

    def __init__(self):
        self.fnv_hasher = FNV1Hasher()
        self.rle_compressor = RLECompressor()
        self.huffman_compressor = HuffmanCompressor()
    
    def display_menu(self):
        print("\n" + "="*50)
        print("      APLICACION DE HASHING Y COMPRESION")
        print("="*50)
        print("1. Hashing FNV-1")
        print("2. Compresion RLE")
        print("3. Compresion Huffman")
        print("4. Todas las operaciones")
        print("5. Salir")
        print("="*50)
    
    def get_user_input(self):
        print("\nIngrese el mensaje de texto:")
        return input().strip()
    
    def run(self):
        print("Bienvenido a la aplicacion de Hashing y Compresion")
        
        while True:
            self.display_menu()
            choice = input("\nSeleccione una opción (1-5): ").strip()
            
            if choice == '5':
                print("C va*")
                break
            
            if choice not in ['1', '2', '3', '4']:
                print("Opción inválida. Por favor, seleccione 1-5.")
                continue
            
            message = self.get_user_input()
            
            if not message:
                print("El mensaje no puede estar vacío.")
                continue
            
            try:
                if choice == '1':
                    self.fnv_hasher.calculate_hash(message)
                
                elif choice == '2':
                    self.rle_compressor.perform_compression(message)
                
                elif choice == '3':
                    self.huffman_compressor.perform_compression(message)
                
                elif choice == '4':
                    print("\n" + "="*60)
                    print("EJECUTANDO TODAS LAS OPERACIONES")
                    print("="*60)
                    
                    hash_value = self.fnv_hasher.calculate_hash(message)
                    
                    rle_compressed, rle_original, rle_compressed_size = self.rle_compressor.perform_compression(message)
                    
                    huffman_compressed, huffman_original, huffman_compressed_size = self.huffman_compressor.perform_compression(message)
                    
                    print("\n" + "="*60)
                    print("RESUMEN FINAL")
                    print("="*60)
                    print(f"Hash FNV-1: {hash_value}")
                    print(f"Compresión RLE: {rle_compressed_size}/{rle_original} bytes")
                    print(f"Compresión Huffman: {huffman_compressed_size}/{huffman_original} bytes")
                    print("="*60)
                
                input("\nPresione Enter para continuar...")
                
            except Exception as e:
                print(f"Error: {str(e)}")
                input("Presione Enter para continuar...")

def main():
    """Función principal"""
    app = ConsoleApp()
    app.run()

if __name__ == "__main__":
    main()