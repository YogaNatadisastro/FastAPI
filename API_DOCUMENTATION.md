# 📋 API Documentation — FastAPI Mental Health Assessment

## Base URL

```
http://localhost:8000
```

> Semua endpoint menggunakan prefix sesuai dengan tag masing-masing router.

---

## 🔐 Authentication

Token JWT diperoleh dari endpoint `/auth/login` dan harus disertakan di header `Authorization` untuk endpoint yang membutuhkan autentikasi.

```
Authorization: Bearer <access_token>
```

---

## 📌 Daftar Endpoint

| No | Tag           | Method | Endpoint                              | Deskripsi                          |
|----|---------------|--------|---------------------------------------|------------------------------------|
| 1  | Auth          | POST   | `/auth/register`                      | Registrasi user baru               |
| 2  | Auth          | POST   | `/auth/login`                         | Login user & dapatkan token JWT    |
| 3  | Assessment    | POST   | `/assessment/start`                   | Mulai sesi assessment baru         |
| 4  | Assessment    | POST   | `/assessment/submit/gad7`             | Submit jawaban form GAD-7          |
| 5  | Assessment    | POST   | `/assessment/submit/hads`             | Submit jawaban form HADS           |
| 6  | Assessment    | GET    | `/assessment/result/{session_id}`     | Ambil hasil berdasarkan session    |
| 7  | Assessment    | GET    | `/assessment/result/user/{user_id}`   | Ambil semua hasil berdasarkan user |
| 8  | BAI / BAI     | GET    | `/bai/questions`                      | Ambil semua pertanyaan BAI         |
| 9  | Questions     | GET    | `/bai/questions?question_type_id=`    | Ambil pertanyaan berdasarkan tipe  |

---

## 🔐 Auth

### 1. Register User

**Method:** `POST`
**URL:** `http://localhost:8000/auth/register`

#### Request Body (JSON)

```json
{
  "username": "johndoe",
  "email": "johndoe@example.com",
  "password": "secret123",
  "admin_code": "BAI-ADMIN-25"
}
```

> **Catatan:** Field `admin_code` bersifat opsional. Jika diisi dengan kode admin yang valid (`BAI-ADMIN-25`), user akan didaftarkan sebagai admin.

#### Response — `200 OK`

```json
{
  "id": 1,
  "username": "johndoe",
  "email": "johndoe@example.com",
  "role": {
    "id": 1,
    "role_name": "admin"
  }
}
```

#### Response — `400 Bad Request` (username/email sudah terdaftar)

```json
{
  "detail": "Username or email already registered"
}
```

---

### 2. Login User

**Method:** `POST`
**URL:** `http://localhost:8000/auth/login`

#### Request Body (JSON)

```json
{
  "username": "johndoe",
  "password": "secret123"
}
```

#### Response — `200 OK`

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

#### Response — `401 Unauthorized` (kredensial salah)

```json
{
  "detail": "Incorrect username or password"
}
```

---

## 🧠 Assessment

### 3. Start Assessment Session

**Method:** `POST`
**URL:** `http://localhost:8000/assessment/start`

#### Request Body (JSON)

```json
{
  "user_id": 1
}
```

#### Response — `200 OK`

```json
{
  "session_id": 42
}
```

#### Response — `500 Internal Server Error`

```json
{
  "detail": "Failed to start session: <error detail>"
}
```

---

### 4. Submit GAD-7 Form

**Method:** `POST`
**URL:** `http://localhost:8000/assessment/submit/gad7`

> **Catatan:** Form GAD-7 membutuhkan tepat **7 jawaban**. Setiap `score_value` bernilai antara **0–3**.

#### Request Body (JSON)

```json
{
  "session_id": 42,
  "answers": [
    { "question_id": 1, "score_value": 2 },
    { "question_id": 2, "score_value": 1 },
    { "question_id": 3, "score_value": 3 },
    { "question_id": 4, "score_value": 0 },
    { "question_id": 5, "score_value": 1 },
    { "question_id": 6, "score_value": 2 },
    { "question_id": 7, "score_value": 1 }
  ]
}
```

#### Response — `200 OK`

```json
{
  "assessment_id": 10,
  "session_id": 42,
  "message": "GAD-7 submitted successfully. Please proceed to HADS form"
}
```

#### Response — `404 Not Found` (session tidak ditemukan)

```json
{
  "detail": "Session not found"
}
```

#### Response — `400 Bad Request` (session tidak aktif)

```json
{
  "detail": "Session is not active"
}
```

#### Response — `422 Unprocessable Entity` (jumlah jawaban tidak tepat 7)

```json
{
  "detail": [
    {
      "type": "too_short",
      "loc": ["body", "answers"],
      "msg": "List should have at least 7 items after validation, not 5",
      "input": "..."
    }
  ]
}
```

---

### 5. Submit HADS Form

**Method:** `POST`
**URL:** `http://localhost:8000/assessment/submit/hads`

> **Catatan:** Form HADS membutuhkan tepat **14 jawaban**. Setiap `score_value` bernilai antara **0–3**. Pertanyaan HADS dibagi menjadi sub-kategori **Anxiety** dan **Depression**.

#### Request Body (JSON)

```json
{
  "session_id": 42,
  "answers": [
    { "question_id": 8,  "score_value": 1 },
    { "question_id": 9,  "score_value": 2 },
    { "question_id": 10, "score_value": 0 },
    { "question_id": 11, "score_value": 3 },
    { "question_id": 12, "score_value": 1 },
    { "question_id": 13, "score_value": 2 },
    { "question_id": 14, "score_value": 1 },
    { "question_id": 15, "score_value": 0 },
    { "question_id": 16, "score_value": 2 },
    { "question_id": 17, "score_value": 1 },
    { "question_id": 18, "score_value": 3 },
    { "question_id": 19, "score_value": 0 },
    { "question_id": 20, "score_value": 1 },
    { "question_id": 21, "score_value": 2 }
  ]
}
```

#### Response — `200 OK`

```json
{
  "assessment_id": 11,
  "session_id": 42,
  "message": "HADS submitted successfully. Assessment session completed."
}
```

#### Response — `404 Not Found` (session tidak ditemukan)

```json
{
  "detail": "Session not found"
}
```

#### Response — `400 Bad Request` (session tidak aktif)

```json
{
  "detail": "Session is not active"
}
```

#### Response — `404 Not Found` (pertanyaan tidak ditemukan)

```json
{
  "detail": "Question id 99 not found"
}
```

---

### 6. Get Result by Session ID

**Method:** `GET`
**URL:** `http://localhost:8000/assessment/result/{session_id}`

**Contoh URL:** `http://localhost:8000/assessment/result/42`

#### Path Parameter

| Parameter    | Tipe | Keterangan         |
|--------------|------|--------------------|
| `session_id` | int  | ID sesi assessment |

#### Response — `200 OK`

```json
{
  "session_id": 42,
  "gad7_result": {
    "total_score": 10,
    "interpretation": "Moderate Anxiety"
  },
  "hads_result": {
    "total_score": 17,
    "anxiety_score": 10,
    "depression_score": 7,
    "interpretation": "Anxiety: Borderline Abnormal |Depression: Normal"
  }
}
```

> **Catatan:** Field `gad7_result` atau `hads_result` bisa bernilai `null` jika bagian tersebut belum disubmit.

#### Response — `404 Not Found`

```json
{
  "detail": "No results found for this session"
}
```

---

### 7. Get All Results by User ID

**Method:** `GET`
**URL:** `http://localhost:8000/assessment/result/user/{user_id}`

**Contoh URL:** `http://localhost:8000/assessment/result/user/1`

#### Path Parameter

| Parameter | Tipe | Keterangan |
|-----------|------|------------|
| `user_id` | int  | ID user    |

#### Response — `200 OK`

```json
{
  "user_id": 1,
  "results": [
    {
      "session_id": 42,
      "gad7_result": {
        "total_score": 10,
        "interpretation": "Moderate Anxiety"
      },
      "hads_result": {
        "total_score": 17,
        "anxiety_score": 10,
        "depression_score": 7,
        "interpretation": "Anxiety: Borderline Abnormal |Depression: Normal"
      }
    },
    {
      "session_id": 38,
      "gad7_result": {
        "total_score": 3,
        "interpretation": "Minimal Anxiety"
      },
      "hads_result": {
        "total_score": 5,
        "anxiety_score": 2,
        "depression_score": 3,
        "interpretation": "Anxiety: Normal |Depression: Normal"
      }
    }
  ]
}
```

#### Response — `404 Not Found` (user tidak ditemukan)

```json
{
  "detail": "User not found"
}
```

#### Response — `404 Not Found` (tidak ada sesi assessment)

```json
{
  "detail": "No assessment sessions found for this user"
}
```

#### Response — `404 Not Found` (tidak ada hasil)

```json
{
  "detail": "No results found for this user"
}
```

---

## 📝 Questions

### 8. Get All Questions (BAI / Semua Tipe)

**Method:** `GET`
**URL:** `http://localhost:8000/bai/questions`

> Endpoint ini tersedia di dua router: `/bai/questions` (form_routes) dan `/bai/questions` (question_routes via prefix `/bai`).

#### Response — `200 OK`

```json
[
  {
    "id": 1,
    "question_text": "Feeling nervous, anxious, or on edge",
    "order_number": 1,
    "question_type_id": 1,
    "sub_category": null
  },
  {
    "id": 8,
    "question_text": "I feel tense or 'wound up'",
    "order_number": 1,
    "question_type_id": 2,
    "sub_category": "Anxiety"
  }
]
```

#### Response — `404 Not Found`

```json
{
  "detail": "Questions not found"
}
```

---

### 9. Get Questions by Type

**Method:** `GET`
**URL:** `http://localhost:8000/bai/questions?question_type_id={id}`

**Contoh URL:** `http://localhost:8000/bai/questions?question_type_id=1`

#### Query Parameter

| Parameter          | Tipe | Wajib | Keterangan                                                |
|--------------------|------|-------|-----------------------------------------------------------|
| `question_type_id` | int  | Tidak | Tipe pertanyaan: `1` = GAD-7, `2` = HADS. Nilai minimal 1 |

#### Response — `200 OK` (GAD-7, `question_type_id=1`)

```json
[
  { "id": 1, "question_text": "Feeling nervous, anxious, or on edge",          "order_number": 1, "question_type_id": 1, "sub_category": null },
  { "id": 2, "question_text": "Not being able to stop or control worrying",     "order_number": 2, "question_type_id": 1, "sub_category": null },
  { "id": 3, "question_text": "Worrying too much about different things",       "order_number": 3, "question_type_id": 1, "sub_category": null },
  { "id": 4, "question_text": "Trouble relaxing",                               "order_number": 4, "question_type_id": 1, "sub_category": null },
  { "id": 5, "question_text": "Being so restless that it's hard to sit still", "order_number": 5, "question_type_id": 1, "sub_category": null },
  { "id": 6, "question_text": "Becoming easily annoyed or irritable",          "order_number": 6, "question_type_id": 1, "sub_category": null },
  { "id": 7, "question_text": "Feeling afraid as if something awful might happen", "order_number": 7, "question_type_id": 1, "sub_category": null }
]
```

#### Response — `404 Not Found`

```json
{
  "detail": "Questions not found for question_type_id=99"
}
```

#### Response — `422 Unprocessable Entity` (`question_type_id` kurang dari 1)

```json
{
  "detail": [
    {
      "type": "greater_than_equal",
      "loc": ["query", "question_type_id"],
      "msg": "Input should be greater than or equal to 1",
      "input": "0"
    }
  ]
}
```

---

## 📊 Tabel Interpretasi Skor

### GAD-7 (Generalized Anxiety Disorder - 7 item)

| Total Skor | Interpretasi        |
|------------|---------------------|
| 0 – 4      | Minimal Anxiety     |
| 5 – 9      | Mild Anxiety        |
| 10 – 14    | Moderate Anxiety    |
| 15 – 21    | Severe Anxiety      |

### HADS (Hospital Anxiety and Depression Scale)

Skor Anxiety dan Depression dihitung secara terpisah (masing-masing 0–21):

| Sub-skor | Interpretasi         |
|----------|----------------------|
| 0 – 7    | Normal               |
| 8 – 10   | Borderline Abnormal  |
| 11+      | Abnormal             |

---

## 🔄 Alur Assessment (Assessment Flow)

```
[1] POST /auth/register        → Daftar akun user
[2] POST /auth/login           → Dapatkan access_token
[3] POST /assessment/start     → Mulai sesi (dapatkan session_id)
[4] GET  /bai/questions?question_type_id=1  → Ambil soal GAD-7
[5] POST /assessment/submit/gad7           → Submit jawaban GAD-7
[6] GET  /bai/questions?question_type_id=2  → Ambil soal HADS
[7] POST /assessment/submit/hads           → Submit jawaban HADS
[8] GET  /assessment/result/{session_id}   → Lihat hasil sesi
```

---

*Dokumentasi ini dibuat berdasarkan source code project FastAPI — Mental Health Assessment.*
