# Implementation Plan

- [x] 1. Set up Flask application structure


  - Create app.py with Flask initialization
  - Configure to run on port 8000
  - Set up templates directory
  - _Requirements: 4.4_

- [x] 2. Implement CGPA calculation logic


  - [x] 2.1 Create calculate_cgpa function


    - Write function that takes list of courses (grade_point, credit pairs)
    - Implement formula: sum(grade_point × credit) / sum(credit)
    - Handle edge cases (empty list, zero credits)
    - _Requirements: 2.4_
  
  - [ ]* 2.2 Write property test for CGPA calculation accuracy
    - **Property 1: CGPA calculation accuracy**
    - **Validates: Requirements 2.4**
  
  - [ ]* 2.3 Write property test for non-negative CGPA
    - **Property 2: Non-negative CGPA**
    - **Validates: Requirements 2.4**
  
  - [ ]* 2.4 Write property test for CGPA bounds
    - **Property 3: CGPA bounded by maximum grade point**
    - **Validates: Requirements 2.4**


- [x] 3. Create Flask routes


  - [x] 3.1 Implement homepage route (GET /)


    - Render index.html template

    - _Requirements: 1.1_
  
  - [x] 3.2 Implement calculation route (POST /calculate)


    - Accept JSON with courses array
    - Call calculate_cgpa function
    - Return JSON response with CGPA formatted to 2 decimal places
    - Handle errors gracefully
    - _Requirements: 2.4, 3.2_

- [ ] 4. Build HTML template with modern UI
  - [x] 4.1 Create index.html structure


    - Add input field for "How many courses"
    - Add generate button
    - Create container for dynamic course inputs
    - Add calculate button
    - Add result display area in center
    - _Requirements: 1.1, 1.3, 2.1, 3.1_
  
  - [x] 4.2 Implement CSS with glass morphism and gradients

    - Apply gradient background
    - Style inputs with glass morphism effect
    - Create minimal, modern layout
    - Center result display
    - Make UI responsive
    - _Requirements: 4.1, 4.2, 4.3_

- [ ] 5. Implement client-side JavaScript functionality
  - [x] 5.1 Write generateCourseInputs function

    - Read number of courses from input
    - Validate positive integer
    - Dynamically create grade point and credit input pairs
    - Clear previous inputs if regenerating
    - _Requirements: 1.2, 1.3, 2.1_
  
  - [x] 5.2 Write calculateCGPA function

    - Collect all course data from inputs
    - Validate all fields are filled
    - Send POST request to /calculate endpoint
    - Handle response and errors
    - _Requirements: 2.2, 2.3, 2.4_
  
  - [x] 5.3 Write displayResult function

    - Show CGPA result prominently in center
    - Maintain input visibility
    - _Requirements: 3.1, 3.3_
  
  - [ ]* 5.4 Write property test for input validation
    - **Property 4: Input validation prevents invalid generation**
    - **Validates: Requirements 1.4**

- [x] 6. Final integration and testing


  - Wire all components together
  - Test complete user flow
  - Verify UI appearance matches requirements
  - _Requirements: All_
