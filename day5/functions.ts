
interface Invoice {
    invoiceNumber: string;
    invoiceDate: Date;
    customerName: string;
    //expiryDate: Date;
    totalAmount: number;
}


// function signature
function getInvoice(): Invoice {
    return {
        invoiceNumber: "INV-001",
        invoiceDate: new Date("2024-06-26"),
        customerName: "John Doe",
        totalAmount: 100.0,     
    }
}

function printInvoice(invoice: Invoice): void {
    // tick is used to print the value of the variable in the console
    console.log(`Invoice Number: ${invoice.invoiceNumber}`);
    console.log(`Invoice Date: ${invoice.invoiceDate}`);
    console.log(`Customer Name: ${invoice.customerName}`);
    console.log(`Total Amount: ${invoice.totalAmount}`);
}

// calling the function
const invoice = getInvoice();
printInvoice(invoice);