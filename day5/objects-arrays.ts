
// object groups
const invoice1 = {
    invoiceNumber: 12345,
    invoiceDate: "2024-06-26",
    customerName: "John Doe",
    items: [
        { itemName: "Item 1", quantity: 2, price: 10.0 },
        { itemName: "Item 2", quantity: 1, price: 20.0 },
    ],
    totalAmount: 40.0,
};

// Accessing object properties
console.log(invoice1.invoiceNumber); // 12345
console.log(invoice1.customerName); // John Doe
console.log(invoice1.items[0].itemName); // Item 1

// array of objects
const invoices = [
    invoice1,
    {
        invoiceNumber: 12345,
        invoiceDate: "2024-06-26",
        customerName: "John Doe",
        items: [
            { itemName: "Item 1", quantity: 2, price: 10.0 },
            { itemName: "Item 2", quantity: 1, price: 20.0 },
        ],
        totalAmount: 40.0,
    },
    {
        invoiceNumber: 67890,
        invoiceDate: "2024-06-27",
        customerName: "Jane Smith",
        items: [
            { itemName: "Item A", quantity: 3, price: 15.0 },
            { itemName: "Item B", quantity: 2, price: 25.0 },
        ],
        totalAmount: 95.0,
    },
];

// Accessing array of objects
console.log(invoices); // 12345
console.log(invoices[0].customerName); // John