# Odoo 17 Real Estate & Property Management System 🏢

A comprehensive Real Estate ecosystem built on **Odoo 17**, designed to manage the full lifecycle of properties, from construction and ownership to sales and accounting integration.

## 🚀 Key Technical Features

- **Core Property Engine**: Advanced management of Property units, including square footage, amenities, and dynamic pricing.
- **Building & Facility Management**: Hierarchical structure to manage Buildings, Floors, and Units as nested entities.
- **Stakeholder Management**: Dedicated modules for **Owners**, **Clients**, and Tenants with full contact history.
- **Property History Tracking**: A specialized logging system (`property_history`) to track ownership changes and value fluctuations over time.
- **ERP Integration**:
  - **Accounting**: Custom inherited logic for `account.move` to handle property installments and payments.
  - **Sales**: Seamless integration with `sale.order` to convert property inquiries into formal contracts.
- **Modern UI/UX**:
  - **OWL Dashboard**: A reactive dashboard built with **Odoo Web Library** for real-time analytics.
  - **Custom Assets**: Implementation of professional fonts and CSS for a premium enterprise feel.

## 📂 Module Architecture

```text
real_estate/
├── models/             # Property, Building, Owner, History, Sale/Account Inheritance
├── views/              # Kanban, Tree, and Form views for all entities
├── security/           # XML/CSV Access Rights and User Groups
├── static/             # OWL Components (JS/XML), Custom CSS, and Fonts
├── wizard/             # State Transition and Validation Wizards
├── report/             # QWeb PDF Templates for Contracts and Unit Details
└── controllers/        # HTTP Routes for Website/External Integration
```
