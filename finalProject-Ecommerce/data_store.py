# data_store.py
import sqlite3

def init_db():
    conn = sqlite3.connect('nexus_store.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price INTEGER NOT NULL,
            category TEXT NOT NULL,
            brand TEXT NOT NULL,
            spec1 TEXT,
            spec2 TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS procurement_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            department TEXT NOT NULL,
            role TEXT NOT NULL,
            brief TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    cursor.execute("SELECT COUNT(*) FROM products")
    if cursor.fetchone()[0] == 0:
        seed_items = [
            # === LAPTOPS (10 Items) ===
            ("MacBook Air M3", 69542, "laptop", "apple", "Chip: M3", "Weight: 1.24kg"),
            ("Galaxy Book4 Pro", 86942, "laptop", "samsung", "Proc: Ultra 7", "Disp: AMOLED"),
            ("ThinkPad X1 Carbon", 98542, "laptop", "other", "Shell: Carbon", "Proc: vPro"),
            ("ASUS ROG Zephyrus G14", 114995, "laptop", "other", "GPU: RTX 4070", "Display: 120Hz OLED"),
            ("MacBook Pro 14 M3 Pro", 129990, "laptop", "apple", "Chip: M3 Pro", "Memory: 18GB Unified"),
            ("Dell XPS 15 9530", 118500, "laptop", "other", "Proc: i7-13700H", "Screen: 3.5K OLED"),
            ("Lenovo Legion Pro 7i", 145995, "laptop", "other", "GPU: RTX 4080", "Proc: i9-14900HX"),
            ("HP Spectre x360 14", 89990, "laptop", "other", "Type: 2-in-1 Touch", "Proc: Ultra 7"),
            ("Razer Blade 16", 214990, "laptop", "other", "GPU: RTX 4090", "Display: Dual-Mode Mini-LED"),
            ("Acer Swift Go 14", 42999, "laptop", "other", "Proc: Ryzen 7", "Weight: 1.32kg"),

            # === PHONES (10 Items) ===
            ("iPhone 15 Pro", 57942, "phone", "apple", "Chip: A17 Pro", "Body: Titanium"),
            ("Galaxy S24 Ultra", 75342, "phone", "samsung", "AI: Galaxy AI", "Cam: 200MP"),
            ("Google Pixel 8 Pro", 49990, "phone", "other", "Chip: Tensor G3", "Camera: 50MP"),
            ("Asus ROG Phone 8", 60995, "phone", "other", "Proc: SD 8 Gen 3", "Refresh: 165Hz"),
            ("iPhone 15 Plus", 50990, "phone", "apple", "Chip: A16 Bionic", "Display: 6.7\" Super Retina"),
            ("Galaxy Z Fold6", 105990, "phone", "samsung", "Type: Foldable AMOLED", "Proc: SD 8 Gen 3"),
            ("OnePlus 12", 45990, "phone", "other", "Charge: 100W SuperVOOC", "Memory: 16GB RAM"),
            ("Nothing Phone (2)", 32990, "phone", "other", "Interface: Glyph UI", "Chip: SD 8+ Gen 1"),
            ("Xiaomi 14 Ultra", 65990, "phone", "other", "Optics: Leica 1-inch", "Proc: SD 8 Gen 3"),
            ("iPhone SE (3rd Gen)", 24990, "phone", "apple", "Chip: A15 Bionic", "Form: Compact TouchID"),

            # === ACCESSORIES (10 Items) ===
            ("iPad Pro M4", 63742, "accessory", "apple", "Silicon: Apple M4", "Panel: OLED"),
            ("Sony WH-1000XM5", 20242, "accessory", "other", "ANC: V1 Chip", "Bat: 30H"),
            ("Apple Watch Ultra 2", 46342, "accessory", "apple", "Case: Titanium", "Nits: 3000"),
            ("Logitech G Pro X Superlight 2", 8450, "accessory", "other", "Sensor: HERO 2", "Weight: 60g"),
            ("Keychron Q1 Pro", 11250, "accessory", "other", "Layout: 75% Mechanical", "Switches: Banana Key"),
            ("ASUS ROG Swift 32\" OLED", 54995, "accessory", "other", "Resolution: 4K", "Refresh: 240Hz"),
            ("AirPods Pro (2nd Gen)", 12490, "accessory", "apple", "Chip: H2 Audio", "Connector: USB-C"),
            ("Galaxy Buds3 Pro", 10990, "accessory", "samsung", "Sound: Ultra High Quality", "Design: Blade Lights"),
            ("Elgato Stream Deck MK.2", 8950, "accessory", "other", "Keys: 15 LCD Macro", "Interface: Custom Profiles"),
            ("Anker Prime 20K Power Bank", 6450, "accessory", "other", "Output: 200W Max", "Feature: Smart Digital Display")
        ]
        cursor.executemany('''
            INSERT INTO products (name, price, category, brand, spec1, spec2)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', seed_items)
        print(f"Database initialized successfully with {len(seed_items)} premium tech listings.")

    conn.commit()
    conn.close()

DEPT_ROLES = {
    "Hardware Engineering": ["PCB Design", "Embedded Systems"],
    "Software Development": ["Frontend Developer", "Backend Developer"],
    "Cyber Security": ["Penetration Tester", "Security Analyst"],
    "Network Operations": ["Network Engineer", "System Admin"]
}

if __name__ == "__main__":
    init_db()
