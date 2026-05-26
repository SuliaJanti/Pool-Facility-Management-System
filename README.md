
---

# **Pool Facility Management System**  
A full‑stack monitoring and logging system for tracking pool chemistry levels using **Python**, **Streamlit**, and **Supabase Postgres**.  
Built to be able to support real‑time facility operations for the Delta State University Swim & Dive program.

---

## **Overview**
This system provides an internal dashboard for staff to:

- Log pool chemistry levels (pH, chlorine, alkalinity, temperature)
- Track who entered each reading
- View the most recent pool metrics
- Compare changes between entries
- Maintain an audit‑ready history of all submissions

The backend is powered by **Supabase Postgres**, while the frontend is built with **Streamlit** and styled using a custom modern dashboard theme.

---

## **Architecture**

- **Frontend:** Streamlit (Python)
- **Backend:** Supabase Postgres + Supabase Python Client
- **Environment Management:** python-dotenv + uv
- **Styling:** Custom CSS (modern dashboard theme)

---

## **Project Structure**
```
pool-facility-management/
│
├── app/
│   ├── main.py
│   ├── pages/
│   │   └── Pool_Levels.py
│   ├── styles/
│   │   └── styles.css
│   ├── assets/
│   │   └── swim-dive-logo.jpg
│
├── .env
├── .gitignore
├── README.md
├── pyproject.toml
├── uv.lock
```

---

## **Database Schema (Supabase Postgres)**

| Column         | Type        | Description |
|----------------|-------------|-------------|
| `id`           | int (PK)    | Auto‑incrementing primary key |
| `ph`           | float       | Pool pH level |
| `chlorine_ppm` | float       | Chlorine concentration |
| `alkalinity`   | float       | Alkalinity level |
| `temperature`  | float       | Water temperature |
| `notes`        | text        | Optional staff notes |
| `entered`      | timestamptz | Timestamp of entry |
| `entered_by`   | text        | Staff member name |

---

## **Environment Variables**
Create a `.env` file in the project root:

```
SUPABASE_URL=your-url-here
SUPABASE_KEY=your-key-here
```

---

## **Running the Project**

### **1. Install dependencies**
If using uv:

```
uv sync
```

---

### **2. Run the Streamlit app**

```
streamlit run app/main.

```

---

## **UI & Styling**
The dashboard uses a custom **modern CSS theme** inspired by Notion, Linear, and Material UI.

All styling is located in:

```
app/styles/styles.css
```

---

### **Safe Delta Calculations**
Metrics compare the latest two entries, with fallback logic if only one entry exists.

---

### **Error Handling**
- Missing name validation  
- Database insert failure handling  
- Graceful fallback when no data is returned  

---

## **Features**

### **Data Entry**
- Staff name  
- pH  
- Chlorine (ppm)  
- Alkalinity  
- Temperature  
- Notes  

### **Dashboard**
- Latest pool levels  
- “Entered by” tracking  
- Delta comparison between entries  
- Clean metric cards  

---

## **Dependencies**
Key packages:

- `streamlit`
- `supabase`
- `python-dotenv`
- `pandas`
- `uv` (dependency management)

Full list in `pyproject.toml` and `requirements.txt`.

---

## **🛠️ Future Improvements**
- Add authentication (Supabase Auth)
- Add historical charts (Plotly)
- Add notifications for out‑of‑range values
- Add mobile‑friendly layout
- Add role‑based access (admin vs staff)

---

## **License**
MIT License
