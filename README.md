# Student Marks SOAP Web Service
**Built with Python and spyne | SOAP 1.1 | Auto-generated WSDL**

---

## Overview

This is a SOAP (Simple Object Access Protocol) web service built in Python using the spyne library. Every request and response is a structured XML message. The service manages student marks and exposes 6 operations accessible via Postman or any SOAP client.

---

## Requirements

- Python 3.10 (recommended — avoids spyne compatibility issues with 3.12)
- spyne — SOAP library for Python
- lxml — XML parsing and validation
- Postman — for testing SOAP requests

---

## Installation

### Step 1 — Verify Python version
```
python --version
```

### Step 2 — Install dependencies
```
pip install spyne lxml
```

If you are on Python 3.12 and encounter a `ModuleNotFoundError` for `spyne.util.six.moves`, use Python 3.10 instead:
```
py -3.10 -m pip install spyne lxml
```

---

## Running the Service

1. Open a terminal and navigate to the folder containing `student_service.py`
2. Run the service:
```
python student_service.py
```
3. You should see:
```
SOAP Service running at : http://localhost:8000
WSDL available at       : http://localhost:8000/?wsdl
```
4. Open your browser and go to `http://localhost:8000/?wsdl` to confirm the WSDL is generated

---

## Available Operations

| Operation | Description | Input Parameters | Returns |
|---|---|---|---|
| `getMarks` | Get marks for a student | rollNo (string) | marks (integer), -1 if not found |
| `addStudent` | Add a new student record | rollNo, name, marks | Confirmation message |
| `updateMarks` | Update marks for a student | rollNo, marks | Old and new marks confirmation |
| `deleteStudent` | Delete a student record | rollNo (string) | Confirmation message |
| `getAllStudents` | List all students | None | Formatted list of all students |
| `getTopStudents` | List students above a threshold | threshold (integer) | Students with marks >= threshold |

---

## Pre-loaded Student Data

| Roll Number | Name | Marks |
|---|---|---|
| CS001 | Priya Sharma | 87 |
| CS002 | Rahul Verma | 74 |
| CS003 | Anjali Singh | 91 |

---

## Testing with Postman

**Setup for every request:**
- Method: `POST`
- URL: `http://localhost:8000/`
- Headers tab: Key = `Content-Type`, Value = `text/xml`
- Body tab: select `raw`, then select `XML` from the dropdown

---

### 1. getMarks

Returns the marks for a given roll number. Returns -1 if not found.

**Request:**
```xml
<soapenv:Envelope
  xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"
  xmlns:stu="student.marks.service">
  <soapenv:Body>
    <stu:getMarks>
      <stu:rollNo>CS001</stu:rollNo>
    </stu:getMarks>
  </soapenv:Body>
</soapenv:Envelope>
```

**Expected response:**
```xml
<tns:getMarksResponse>
  <tns:getMarksResult>87</tns:getMarksResult>
</tns:getMarksResponse>
```

---

### 2. addStudent

Adds a new student record. Returns an error if the roll number already exists or marks are out of range.

**Request:**
```xml
<soapenv:Envelope
  xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"
  xmlns:stu="student.marks.service">
  <soapenv:Body>
    <stu:addStudent>
      <stu:rollNo>CS004</stu:rollNo>
      <stu:name>Kiran Patel</stu:name>
      <stu:marks>88</stu:marks>
    </stu:addStudent>
  </soapenv:Body>
</soapenv:Envelope>
```

**Expected response:**
```xml
<tns:addStudentResult>
  Student Kiran Patel added successfully with roll number CS004
</tns:addStudentResult>
```

---

### 3. updateMarks

Updates the marks for an existing student.

**Request:**
```xml
<soapenv:Envelope
  xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"
  xmlns:stu="student.marks.service">
  <soapenv:Body>
    <stu:updateMarks>
      <stu:rollNo>CS002</stu:rollNo>
      <stu:marks>95</stu:marks>
    </stu:updateMarks>
  </soapenv:Body>
</soapenv:Envelope>
```

**Expected response:**
```xml
<tns:updateMarksResult>
  Marks updated for Rahul Verma: 74 -> 95
</tns:updateMarksResult>
```

---

### 4. deleteStudent

Deletes a student record by roll number.

**Request:**
```xml
<soapenv:Envelope
  xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"
  xmlns:stu="student.marks.service">
  <soapenv:Body>
    <stu:deleteStudent>
      <stu:rollNo>CS004</stu:rollNo>
    </stu:deleteStudent>
  </soapenv:Body>
</soapenv:Envelope>
```

**Expected response:**
```xml
<tns:deleteStudentResult>
  Student Kiran Patel (CS004) deleted successfully
</tns:deleteStudentResult>
```

---

### 5. getAllStudents

Returns all student records. No input parameters required.

**Request:**
```xml
<soapenv:Envelope
  xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"
  xmlns:stu="student.marks.service">
  <soapenv:Body>
    <stu:getAllStudents/>
  </soapenv:Body>
</soapenv:Envelope>
```

**Expected response:**
```xml
<tns:getAllStudentsResult>
  CS001: Priya Sharma | Marks: 87
  CS002: Rahul Verma  | Marks: 74
  CS003: Anjali Singh | Marks: 91
</tns:getAllStudentsResult>
```

---

### 6. getTopStudents

Returns all students whose marks are greater than or equal to the given threshold, sorted in increasing order of marks.

**Request:**
```xml
<soapenv:Envelope
  xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"
  xmlns:stu="student.marks.service">
  <soapenv:Body>
    <stu:getTopStudents>
      <stu:threshold>85</stu:threshold>
    </stu:getTopStudents>
  </soapenv:Body>
</soapenv:Envelope>
```

**Expected response:**
```xml
<tns:getTopStudentsResult>
  CS001: Priya Sharma | Marks: 87
  CS003: Anjali Singh | Marks: 91
</tns:getTopStudentsResult>
```

---

## Common Errors and Fixes

| Error | Fix |
|---|---|
| Port 8000 already in use | Change port to 8001 in `student_service.py` or kill the process using the port |
| spyne not found | Run: `pip install spyne lxml` |
| ModuleNotFoundError: spyne.util.six.moves | Use Python 3.10 instead of 3.12 |
| Namespace error in Postman | Ensure `xmlns:stu` matches the `tns=` value in the Python file exactly |
| RequestNotAllowed fault | Ensure method is POST and Content-Type header is set to `text/xml` |
| lxml validation error | Remove `validator='lxml'` from `Soap11()` temporarily |

---

## Important Notes

- SOAP only uses POST requests — GET is not supported for operations
- The WSDL is auto-generated by spyne — never write it by hand
- All data is stored in memory — restarting the service resets it to the original 3 students
- The service runs on `http://localhost:8000` by default

