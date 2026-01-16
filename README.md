# Digizilla Odoo Assessment

A custom Odoo 19 addon module developed as a technical assessment for Digizilla.

## 📋 Table of Contents

- [Overview](#overview)
- [Requirements](#requirements)
- [Installation](#installation)
- [Module Structure](#module-structure)
- [Features](#features)
- [Technical Specifications](#technical-specifications)
- [Usage Guide](#usage-guide)
- [Security](#security)
---

## 🎯 Overview

The **Digizilla** module is a custom Odoo addon that provides customer management functionality with advanced features including:
- Customer information management
- Sales order tracking
- Tag-based categorization
- PDF report generation
- Role-based access control

---

## 📦 Requirements

### System Requirements
- Docker & Docker Compose
- Git (optional, for version control)

### Odoo Dependencies
- `base` - Odoo base module
- `sale` - Sales management module
- `mail` - Messaging and chatter functionality

---

## 🚀 Installation

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd digizilla_odoo_assessment
```

### Step 2: Start Docker Containers
```bash
docker compose up -d
```

### Step 3: Access Odoo
Open your browser and navigate to:
```
http://localhost:8069
```

### Step 4: Create Database
1. Create a new database with demo data
2. Set master password: `admin`
3. Database name: `odoo`

### Step 5: Install the Module
1. Go to **Apps** menu
2. Remove the "Apps" filter
3. Search for "Digizilla"
4. Click **Install**

### Step 6: Assign User Permissions
1. Go to **Settings** → **Users & Companies** → **Users**
2. Select your user
3. Enable **Digizillians** group under "Other" section
4. Save

---

## 📁 Module Structure

```
digizilla_addon/
├── __init__.py                    # Module initialization
├── __manifest__.py                # Module manifest/configuration
├── models/
│   ├── __init__.py
│   └── digizilla.py               # Main model definitions
├── views/
│   ├── digizilla_views.xml        # Form, List, Kanban, Pivot views
│   └── digizilla_menu.xml         # Menu definitions
├── security/
│   ├── security_groups.xml        # Security groups
│   └── ir.model.access.csv        # Access control rules
├── reports/
│   ├── digizilla_report.xml       # Report action
│   └── digizilla_report_template.xml  # PDF report template
├── data/
│   └── demo_data.xml              # Demo/sample data
└── static/
    └── src/
        └── js/
            ├── digizilla_form.js  # JavaScript customizations
            └── digizilla_form.xml # JS template overrides
```

---

## ✨ Features

### 1. Model: `digizilla.digizilla`

| Field | Type | Description |
|-------|------|-------------|
| `name` | Char | Customer name (required) |
| `gender` | Selection | Male / Female |
| `country_id` | Many2one | Link to country |
| `birth_date` | Date | Customer's birth date |
| `age` | Float | Computed from birth date |
| `tag_ids` | Many2many | Customer tags |
| `customer_id` | Many2one | Link to res.partner (required) |
| `no_of_sales_orders` | Float | Computed count of sales orders |
| `notes` | Html | Rich text notes |
| `comments` | Text | Plain text comments |

### 2. Model: `digizilla.tag`

| Field | Type | Description |
|-------|------|-------------|
| `name` | Char | Tag name (required) |
| `color` | Integer | Color index for display |

---

## 🔧 Technical Specifications

### Views Implemented

#### Form View
- Two-column layout with Personal Information and Customer Details
- **Notes** tab with HTML editor
- **Comments** tab with text field
- Integrated **Chatter** (Messages & Log)
- Create button hidden via JavaScript

#### List View
- Visible fields: Name, Age, Tags, Birth Date, Customer
- Optional fields (hidden by default): Country, Gender

#### Kanban View
- Card display showing: Name, Age, Customer, Sales Orders, Tags

#### Pivot View
- Rows: Country
- Columns: Gender
- Measures: Number of Sales Orders, Age

#### Search View
- Search by: Name, Customer, Country
- Filters: Male, Female
- Group by: Gender, Country

### Reports

#### PDF Report
- Accessible from form view via **Print** button
- Includes all model fields
- Professional layout with company header/footer

### Computed Fields

#### Age Calculation
```python
@api.depends('birth_date')
def _compute_age(self):
    for record in self:
        if record.birth_date:
            today = date.today()
            delta = relativedelta(today, record.birth_date)
            record.age = delta.years + (delta.months / 12.0)
        else:
            record.age = 0.0
```

#### Sales Orders Count
```python
@api.depends('customer_id')
def _compute_no_of_sales_orders(self):
    for record in self:
        if record.customer_id:
            record.no_of_sales_orders = float(
                self.env['sale.order'].search_count([
                    ('partner_id', '=', record.customer_id.id)
                ])
            )
        else:
            record.no_of_sales_orders = 0.0
```

---

## 📖 Usage Guide

### Creating a New Record

1. Navigate to **Digizilla** → **Digizilla**
2. Click **New**
3. Fill in the required fields:
   - **Name**: Customer name
   - **Customer**: Select from existing partners
4. Optionally fill:
   - Gender, Country, Birth Date
   - Add Tags
   - Write Notes and Comments
5. Click **Save**

### Viewing Records

| View | Access |
|------|--------|
| List | Default view, shows all records |
| Kanban | Click Kanban icon in view switcher |
| Pivot | Click Pivot icon for analytics |
| Form | Click any record to open |

### Generating PDF Report

1. Open a record in Form view
2. Click **Print** button (or gear icon)
3. Select **Digizilla Report**
4. PDF will download automatically

### Managing Tags

1. Go to **Digizilla** → **Configuration** → **Tags**
2. Add, edit, or delete tags
3. Assign colors for visual distinction

---

## 🔒 Security

### Security Group: Digizillians

The module creates a custom security group called **Digizillians** that controls access to:
- Digizilla menu
- All CRUD operations on `digizilla.digizilla`
- All CRUD operations on `digizilla.tag`

### Access Rights

| Model | Group | Read | Write | Create | Delete |
|-------|-------|------|-------|--------|--------|
| digizilla.digizilla | Digizillians | ✅ | ✅ | ✅ | ✅ |
| digizilla.tag | Digizillians | ✅ | ✅ | ✅ | ✅ |

### Assigning Access

To give a user access to the Digizilla module:

1. Go to **Settings** → **Users & Companies** → **Users**
2. Select the user
3. Scroll to **Other** section
4. Check **Digizillians**
5. Save

---

## 🛠️ Development Notes

### Docker Commands

```bash
# Start containers
docker compose up -d

# Stop containers
docker compose down

# View logs
docker logs -f digizilla_odoo_assessment-odoo-1

# Restart Odoo
docker compose restart odoo

# Upgrade module via database
docker exec -it digizilla_odoo_assessment-db-1 psql -U odoo -d odoo -c \
  "UPDATE ir_module_module SET state = 'to upgrade' WHERE name = 'digizilla_addon';"
docker compose restart odoo
```

### File Locations

| Component | Path |
|-----------|------|
| Addons | `./addons/digizilla_addon/` |
| Database | Docker volume: `postgres_data` |
| Filestore | Docker volume: `odoo_filestore` |

---

## 📊 Demo Data

The module includes sample data for testing:

### Tags
- VIP (Color: 1)
- Premium (Color: 2)
- New Customer (Color: 3)
- Loyal (Color: 4)

### Sample Records
| Name | Gender | Country | Tags |
|------|--------|---------|------|
| Ahmed Hassan | Male | Egypt | VIP, Loyal |
| Fatima Ali | Female | Saudi Arabia | Premium |
| Mohamed Salah | Male | Egypt | New Customer |
| Sara Ahmed | Female | UAE | VIP, Premium |
| Omar Khalil | Male | Jordan | Loyal |

---

## 📝 Requirements Checklist

| Requirement | Status |
|-------------|--------|
| Model: Digizilla | ✅ |
| Field: Name (Char, required) | ✅ |
| Field: Gender (Selection) | ✅ |
| Field: Country (Many2one) | ✅ |
| Field: Birth Date (Date) | ✅ |
| Field: Age (Float, computed) | ✅ |
| Field: Tags (Many2many) | ✅ |
| Field: Customer (Many2one, required) | ✅ |
| Field: No. of Sales Orders (Float, related) | ✅ |
| Field: Notes (Html) | ✅ |
| Field: Comments (Char/Text) | ✅ |
| Form View with Notes tab | ✅ |
| Form View with Comments tab | ✅ |
| Form View with Messages & Log | ✅ |
| Kanban View (Name, Age, Tags, Customer, Sales Orders) | ✅ |
| List View (Name, Age, Tags, Birth Date, Customer) | ✅ |
| List View optional fields (Country, Gender) | ✅ |
| Pivot View | ✅ |
| PDF Report with all fields | ✅ |
| Report accessible from form view | ✅ |
| Security Group: Digizillians | ✅ |
| JavaScript: Hide Create button | ✅ |

---
