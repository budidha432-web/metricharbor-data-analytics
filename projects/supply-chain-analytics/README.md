# Supply Chain Analytics | Inventory, Suppliers & Delivery

## Objective
Provide visibility into inventory health, supplier reliability, purchase orders and delivery performance.

## Core questions
Which SKUs are below reorder point? Which suppliers miss promised dates? How much inventory is slow-moving or excess? Where are lead times variable? What is the value and age of open purchase orders?

## KPI definitions
| KPI | Definition |
|---|---|
| OTIF | Deliveries on/before promise date and in full / eligible deliveries |
| Supplier lead time | Receipt date − PO release date |
| Inventory days of cover | Available inventory / average daily demand |
| Fill rate | Units shipped / units ordered |
| Backorder rate | Backordered lines / eligible order lines |
| Inventory turnover | COGS / average inventory value |

## Model
FactPurchaseOrderLine, FactShipment, FactInventorySnapshot, DimDate, DimSupplier, DimProduct and DimWarehouse. Inventory snapshots are semi-additive: do not sum stock across dates.

## Dashboard
Executive supply chain, supplier scorecard, inventory risk, delivery exceptions and SKU drill-through.

Validate units of measure, partial receipts, cancelled POs, split shipments, promised-date changes, snapshot timestamp and key integrity. Synthetic data only.
