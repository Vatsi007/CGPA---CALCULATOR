from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def calculate_cgpa(courses):
    """
    Calculate CGPA from a list of courses.
    
    Args:
        courses: List of dicts with 'grade_point' and 'credit' keys
        
    Returns:
        float: Calculated CGPA
        
    Raises:
        ValueError: If courses is empty or total credits is zero
    """
    if not courses:
        raise ValueError("No courses provided")
    
    total_points = 0
    total_credits = 0
    
    for course in courses:
        grade_point = float(course['grade_point'])
        credit = float(course['credit'])
        total_points += grade_point * credit
        total_credits += credit
    
    if total_credits == 0:
        raise ValueError("Total credits cannot be zero")
    
    return total_points / total_credits

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json()
        courses = data.get('courses', [])
        
        cgpa = calculate_cgpa(courses)
        return jsonify({'cgpa': round(cgpa, 2)})
    
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except (KeyError, TypeError) as e:
        return jsonify({'error': 'Invalid input data'}), 400

if __name__ == '__main__':
    app.run(debug=True, port=8000)
