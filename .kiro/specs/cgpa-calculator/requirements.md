# Requirements Document

## Introduction

A web-based CGPA (Cumulative Grade Point Average) calculator built with Python Flask that allows students to calculate their CGPA by entering grade points and credits for multiple courses. The application features a modern, minimal UI with glass morphism and gradient effects.

## Glossary

- **CGPA Calculator**: The web application system that computes cumulative grade point average
- **Grade Point**: The numerical value representing the grade achieved in a course (e.g., 10.0 for O,9.0 for A, 8.0 for B)
- **Credit**: The weight or unit value assigned to a course
- **Course**: An academic subject with associated grade point and credit values

## Requirements

### Requirement 1

**User Story:** As a student, I want to specify how many courses I'm calculating for, so that the system generates the appropriate number of input fields.

#### Acceptance Criteria

1. WHEN the CGPA Calculator loads THEN the CGPA Calculator SHALL display a homepage with one input box labeled "How many courses" and a generate button
2. WHEN a user enters a number in the courses input THEN the CGPA Calculator SHALL accept positive integer values
3. WHEN a user clicks the generate button THEN the CGPA Calculator SHALL create dynamic input pairs (grade point and credit) for each course
4. WHEN invalid input is provided THEN the CGPA Calculator SHALL prevent generation and maintain current state

### Requirement 2

**User Story:** As a student, I want to enter grade points and credits for each course, so that I can calculate my CGPA accurately.

#### Acceptance Criteria

1. WHEN dynamic inputs are generated THEN the CGPA Calculator SHALL create two input fields (grade point and credit) for each course number
2. WHEN a user enters values THEN the CGPA Calculator SHALL accept numerical inputs for both grade point and credit fields
3. WHEN all course data is entered THEN the CGPA Calculator SHALL enable the calculate button
4. WHEN a user clicks calculate THEN the CGPA Calculator SHALL compute CGPA using the formula: sum(grade_point × credit) / sum(credit)

### Requirement 3

**User Story:** As a student, I want to see my calculated CGPA displayed prominently, so that I can quickly understand my academic performance.

#### Acceptance Criteria

1. WHEN calculation completes THEN the CGPA Calculator SHALL display the CGPA result in the center of the page
2. WHEN displaying results THEN the CGPA Calculator SHALL format CGPA to two decimal places
3. WHEN displaying results THEN the CGPA Calculator SHALL maintain visibility of all input data

### Requirement 4

**User Story:** As a user, I want a modern and minimal interface, so that the application is pleasant and easy to use.

#### Acceptance Criteria

1. THE CGPA Calculator SHALL implement a glass morphism design aesthetic
2. THE CGPA Calculator SHALL incorporate gradient visual effects
3. THE CGPA Calculator SHALL maintain a minimal, uncluttered layout
4. THE CGPA Calculator SHALL run on port 8000
5. THE CGPA Calculator SHALL operate without requiring a database
