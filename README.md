# Aplikasi Manajemen Produk Flutter FastAPI

Aplikasi manajemen produk yang dibangun menggunakan Flutter sebagai frontend, FastAPI sebagai backend, dan MySQL sebagai database. Aplikasi ini menerapkan konsep REST API dan mendukung operasi CRUD (Create, Read, Update, Delete).

## Fitur

- Menampilkan daftar produk
- Menampilkan detail produk
- Menambahkan produk baru
- Mengubah data produk
- Menghapus produk
- Integrasi REST API
- State Management menggunakan Provider
- Penyimpanan data menggunakan MySQL

---

## Teknologi yang Digunakan

### Frontend
- Flutter
- Provider
- HTTP Package
- Material Design 3

### Backend
- FastAPI
- PyMySQL
- Pydantic
- Uvicorn

### Database
- MySQL

---

## Struktur Project

```bash
project/
│
├── backend/
│   └── main.py
│
├── frontend/
│   ├── lib/
│   │   └── main.dart
│   └── pubspec.yaml
│
└── README.md
```

---

## Desain Database

### Membuat Database

```sql
CREATE DATABASE product_api;
```

### Menggunakan Database

```sql
USE product_api;
```

### Membuat Tabel Produk

```sql
CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    price DOUBLE NOT NULL,
    rating DOUBLE NOT NULL,
    thumbnail TEXT NOT NULL
);
```

---

## Instalasi Backend

### 1. Install Dependency

```bash
pip install fastapi uvicorn pymysql
```

### 2. Menjalankan Server

```bash
uvicorn main:app --reload
```

Server akan berjalan pada:

```text
http://127.0.0.1:8000
```

Dokumentasi API Swagger:

```text
http://127.0.0.1:8000/docs
```

---

## Instalasi Frontend

### 1. Install Dependency Flutter

```bash
flutter pub get
```

### 2. Dependency yang Digunakan

```yaml
dependencies:
  flutter:
    sdk: flutter

  provider: ^6.1.2
  http: ^1.2.1
```

### 3. Menjalankan Aplikasi

```bash
flutter run
```

---

## Endpoint API

### Menampilkan Semua Produk

```http
GET /products
```

### Menampilkan Detail Produk

```http
GET /products/{id}
```

### Menambahkan Produk

```http
POST /products
```

### Mengubah Data Produk

```http
PUT /products/{id}
```

### Menghapus Produk

```http
DELETE /products/{id}
```

---

## Contoh Data Produk

```json
{
  "title": "iPhone 15",
  "description": "Smartphone terbaru dari Apple",
  "price": 999.99,
  "rating": 4.8,
  "thumbnail": "https://example.com/image.jpg"
}
```

---

## Tujuan Pembelajaran

Proyek ini dibuat untuk mempelajari:

- Pengembangan REST API menggunakan FastAPI
- Operasi CRUD pada database MySQL
- Integrasi Flutter dengan REST API
- State Management menggunakan Provider
- Pengelolaan data menggunakan HTTP Request
- Pengembangan aplikasi Fullstack Mobile

---

## Tampilan Aplikasi

Fitur utama aplikasi:

- Halaman daftar produk
- Halaman detail produk
- Form tambah produk
- Form edit produk
- Dialog konfirmasi hapus produk

---

## Pengembang

**Amay**

Mahasiswa dan Fullstack Developer yang sedang mempelajari pengembangan aplikasi mobile dan backend menggunakan Flutter, FastAPI, dan MySQL.
