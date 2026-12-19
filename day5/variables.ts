// Variables

// constant variable - data type: String
const firstName: string = "John Doe";

// variable variable - data type: Number
let age: number = 30;
let accountBalance: number = 1000.50;

// boolean
let isActive: boolean = true;

// no value assigned
let lastName: string | null = null;
console.log(lastName); // null

lastName = "Smith";
console.log(lastName); // "Smith"
console.log(typeof lastName); // string

// let email: string | null = null;

let email: string | null = "babu@testleaf.com";

// var vs let vs const
let cardNumber: number | string | null = 30;

console.log(typeof firstName); // string
console.log(typeof age); // number
console.log(typeof accountBalance); // number
console.log(typeof isActive); // boolean
console.log(typeof email); // object

let lastVisit: null | string  = null;

console.log(typeof lastVisit, lastVisit);

lastVisit = "yesterday"
console.log(typeof lastVisit, lastVisit) 

//lastVisit = 123
console.log(typeof lastVisit, lastVisit) 


// ts --> compiled to js 