interface Patient {
    patientId: number;
    name: string;
    age: number;
    medicalHistory: {
        type: string;
        fromWhen: Date;
        familyHistory: boolean;
    };
}

// Write a function to add a new patient to an array of patients
function addPatient(patients: Patient[], newPatient: Patient): void {
    patients.push(newPatient);
}

// Write a function to display the details of all patients
function displayPatients(patients: Patient[]): void {
    for (let patient of patients) {
        console.log(getPatientDetails(patient));
        if (patient.age > 60) {
            console.log(`${patient.name} is a senior citizen.`);
        }
    }
}

// Get patient details as a formatted string
function getPatientDetails(patient: Patient): string {
    return `Patient ID: ${patient.patientId}, Name: ${patient.name}, Age: ${patient.age}, Medical History: ${patient.medicalHistory}`;
}

// Use a switch statement to categorize patients based on their medical 
function categorizePatient(patient: Patient): string {
    switch (patient.medicalHistory.type) {
        case "Diabetes":
            return `${patient.name} has Diabetes.`;
        case "Hypertension":
            return `${patient.name} has Hypertension.`;
        case "None":
            return `${patient.name} has no medical history.`;
        default:
            return `${patient.name} has an unknown medical history.`;
    }
}

// Example usage
let patients: Patient[] = [];

addPatient(patients, {
    patientId: 1,
    name: "John Doe",
    age: 65,
    medicalHistory: {
        type: "Diabetes",
        fromWhen: new Date("2020-01-01"),
        familyHistory: true,
    },
});

addPatient(patients, {
    patientId: 2,
    name: "Jane Smith",
    age: 55,
    medicalHistory: {
        type: "Hypertension",
        fromWhen: new Date("2018-05-15"),
        familyHistory: false,
    },
});

displayPatients(patients);

for (let patient of patients) {
    console.log(categorizePatient(patient));
}
