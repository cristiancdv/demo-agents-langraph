from db.configDb import create_tables_handler
from service.createAIWorkflow import init_workflow_AI

initial_path = "s3://comprobantes-pdf-proveedores-iicp/invoices/1028/20250401133740_NCA-1405-00036419.pdf_page_1.pdf"
create_tables_handler()
init_workflow_AI(initial_path)
