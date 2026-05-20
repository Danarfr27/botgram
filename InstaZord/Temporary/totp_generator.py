import pyotp
import base64

def generate_totp_codes(input_string):
    try:
        # Menggunakan string input sebagai seed untuk generate kode TOTP
        # Mengkonversi input string ke base32 yang valid
        seed = base64.b32encode(input_string.encode('utf-8')).decode('utf-8')
        
        # Generate 6-digit TOTP
        totp6 = pyotp.TOTP(seed, digits=6)
        code6 = totp6.now()
        
        # Generate 8-digit TOTP
        totp8 = pyotp.TOTP(seed, digits=8)
        code8 = totp8.now()
        
        return code6, code8
    except Exception as e:
        print(f"Error: {str(e)}")
        return None, None

def main():
    print("Masukkan kode akun:")
    input_data = input().strip()
    
    code6, code8 = generate_totp_codes(input_data)
    
    if code6 and code8:
        print(f"\nKode A2F:")
        print(f"6 digit: {code6}")
        print(f"8 digit: {code8}")

if __name__ == "__main__":
    main()