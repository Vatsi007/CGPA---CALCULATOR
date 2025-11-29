# Design Document

## Overview

The CGPA Calculator is a lightweight Flask web application that provides an interactive interface for calculating cumulative grade point averages. The system uses client-side JavaScript for dynamic form generation and server-side Python for CGPA computation.

## Architecture

**Technology Stack:**
- Backend: Python Flask (minimal setup, single route)
- Frontend: HTML5, CSS3 (glass morphism + gradients), Vanilla JavaScript
- Port: 8000
- Storage: None (stateless application)

**Application Flow:**
1. User accesses homepage
2. User specifies number of courses
3. JavaScript generates dynamic input fields
4. User fills in grade points and credits
5. Form submits to Flask backend
6. Server calculates CGPA
7. Result displayed on same page

## Components and Interfaces

### Backend Component (Flask)

**app.py**
- Route `/` (GET): Serves the HTML template
- Route `/calculate` (POST): Receives course data, computes CGPA, returns result

**Interface:**
```python
POST /calculate
Request: {
  "courses": [
    {"grade_point": float, "credit": float},
    ...
  ]
}
Response: {
  "cgpa": float
}
```

### Frontend Component

**index.html**
- Input field for number of courses
- Generate button
- Dynamic container for course inputs
- Calculate button
- Result display area

**JavaScript Functions:**
- `generateCourseInputs()`: Creates dynamic input fields
- `calculateCGPA()`: Submits form data to backend
- `displayResult()`: Shows CGPA in center

## Data Models

**Course Data (Client-side):**
```javascript
{
  grade_point: Number,
  credit: Number
}
```

**Calculation Request:**
```python
{
  "courses": List[Dict[str, float]]
}
```

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property 1: CGPA calculation accuracy
*For any* list of courses with valid grade points and credits, the calculated CGPA should equal the sum of (grade_point × credit) divided by the sum of credits
**Validates: Requirements 2.4**

### Property 2: Non-negative CGPA
*For any* valid input with non-negative grade points and credits, the resulting CGPA should be non-negative
**Validates: Requirements 2.4**

### Property 3: CGPA bounded by maximum grade point
*For any* list of courses, if all grade points are less than or equal to a maximum value M, then the CGPA should also be less than or equal to M
**Validates: Requirements 2.4**

### Property 4: Input validation prevents invalid generation
*For any* non-positive integer input for number of courses, the system should prevent dynamic input generation and maintain current state
**Validates: Requirements 1.4**

## Error Handling

- Invalid number of courses: Client-side validation prevents generation
- Non-numeric inputs: HTML5 input type validation
- Empty fields: Form validation before submission
- Zero total credits: Backend returns error message
- Server errors: Display user-friendly error message

## Testing Strategy

**Fast-track mode: Tests marked as optional**

**Unit Testing:**
- Test CGPA calculation function with known inputs
- Test edge cases (single course, zero handling)

**Property-Based Testing:**
- Library: Hypothesis (Python)
- Minimum iterations: 100
- Properties to test: Properties 1-4 listed above
- Each test tagged with format: **Feature: cgpa-calculator, Property {N}: {text}**

**Manual Testing:**
- UI rendering and responsiveness
- Glass morphism and gradient effects
- Dynamic input generation
- Result display positioning
