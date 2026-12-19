// exporting an empty object to indicate that this file is a module
export {};

interface Invoice {
    invoiceNumber: string;
    invoiceDate: Date;
    customerName: string;
    items: InvoiceItem[];
    totalAmount: number;
}

// nested interface for invoice items
interface InvoiceItem {
    description: string;
    quantity: number;
    unitPrice: number;
    totalPrice: number;
}

// assigning values to the interface
const invoice: Invoice = {
    invoiceNumber: "INV-001",
    invoiceDate: new Date("2024-06-26"),
    customerName: "John Doe",
    items: [
        {
            description: "Product A",
            quantity: 2,
            unitPrice: 50,
            totalPrice: 100,
        },
        {
            description: "Product B",
            quantity: 1,
            unitPrice: 75,
            totalPrice: 75,
        },
    ],
    totalAmount: 175,
};

console.log(invoice);