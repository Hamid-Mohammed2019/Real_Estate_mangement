:

🏡 Real Estate Management System

Overview:
The Real Estate Management System is a comprehensive platform built on Odoo 17 to manage properties, owners, tenants, contracts, payments, and property history. The system allows tracking the status of each property, organizing contracts and tenants, and maintaining records of payments and status changes efficiently and easily.

🔹 Key Features

Property Management (property)

Record property details: name, type (sale/rent), price, area, number of bedrooms, and facilities.

Track property status: new, available, sold, rented, or closed.

Include images and full property descriptions.

Owner Management (property.owner)

Store owner information: name, phone, email.

Link each owner to their properties.

Tenant Management (property.tenant)

Store tenant details and link them to their contracts.

Track current and historical contracts for each tenant.

Contract Management (property.contract)

Record sale or rental contracts for each property.

Track start/end dates, amounts, and contract status.

Link contracts to both owners and tenants.

Payment Management (property.payment)

Record payments for rentals or property purchases.

Track payment amounts, dates, and status.

Property History (property.history)

Track all property status changes.

Record who changed the status and the old/new values.

Property Details (property.line)

Store additional property details such as rooms, parking, gardens, and extra services.

🔹 Technical Features

Built on Odoo 17 with support for Mail Threading and Activity Mixin for change tracking.

Uses One2many and Many2one relationships to connect properties with owners, tenants, and contracts.

Automatically calculates differences between expected and actual sale prices.

Provides Tree and Form views for each model for user-friendly management.

Automatic tracking of property status changes.
