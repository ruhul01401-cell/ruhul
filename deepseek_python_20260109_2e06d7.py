import os
import zipfile
import json

def create_complete_zip():
    # ZIP ফাইল তৈরি
    zip_filename = "saudi_einvoice_complete.zip"
    
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        
        # 1. প্যাকেজ JSON ফাইল
        package_json = {
            "name": "saudi-einvoice",
            "version": "1.0.0",
            "description": "Saudi ZATCA Compliant E-Invoice System",
            "main": "backend/server.js",
            "scripts": {
                "start": "node backend/server.js",
                "dev": "nodemon backend/server.js"
            },
            "dependencies": {
                "express": "^4.18.2",
                "mysql2": "^3.6.0",
                "cors": "^2.8.5",
                "body-parser": "^1.20.2",
                "qrcode": "^1.5.3",
                "bcrypt": "^5.1.1",
                "jsonwebtoken": "^9.0.2",
                "dotenv": "^16.3.1"
            },
            "devDependencies": {
                "nodemon": "^3.0.1"
            }
        }
        
        zipf.writestr("package.json", json.dumps(package_json, indent=2))
        
        # 2. README ফাইল
        readme_content = """# 🇸🇦 Saudi E-Invoice System
## ZATCA Compliant Electronic Invoice System

### Features
- Saudi ZATCA compliant invoices
- QR Code generation
- Bilingual (English/Arabic) interface
- Secure authentication
- MySQL database

### Installation
1. Install Node.js and MySQL
2. Extract this ZIP file
3. Run: `npm install` in the project folder
4. Setup database: `mysql -u root -p < database.sql`
5. Configure `.env` file from `.env.example`
6. Run: `npm start`

### Default Login
- **Username**: admin
- **Password**: admin

### Access Application
- Frontend: http://localhost:3000/frontend/index.html
- Backend API: http://localhost:3000/api/

### Project Structure