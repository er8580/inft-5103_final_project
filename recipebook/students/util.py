from django.db import transaction
from .models import Student
from django.contrib import messages

# For data visualization methods
# The necessary imports for the data visualization are courtesy of DisneylandSC on Stack Overflow.
# Source: https://stackoverflow.com/questions/48286094/serving-matplotlib-graphs-with-django-without-saving
import io
import base64
import matplotlib
matplotlib.use("Agg") # Prevents opening GUI window
import matplotlib.pyplot as plt


# Helper method that creates CustomRecipe objects in database from CSV file
# Courtesy of Artur and leandrodesouzadev on Django Forums.
# Source: https://forum.djangoproject.com/t/sync-database-with-external-csv-files/17886
def add_student(reader):
    lowercase_headers = []
    for name in reader.fieldnames:
        lowercase_headers.append(name.strip().lower())
    reader.fieldnames = lowercase_headers

    with transaction.atomic():
        for row in reader:
            Student.objects.create(
                    student_id=row["student_id"],
                    program=row["program"],
                    academic_year=int(row["academic_year"]),
                    study_hours_per_week=int(row["study_hours_per_week"]),
                    attendance_percent=int(row["attendance_percent"]),
                    assignment_score=int(row["assignment_score"]),
                    midterm_score=int(row["midterm_score"]),
                    final_exam_score=int(row["final_exam_score"]),
                    overall_score=float(row["overall_score"]),
                    grade=row["grade"]
            )


# Data visualization helper methods
# Render image to base64 PNG and free memory
# Most of the logic in the below method courtesy of DisneylandSC on Stack Overflow.
# Source: https://stackoverflow.com/questions/48286094/serving-matplotlib-graphs-with-django-without-saving
def fig_to_base64(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png")
    plt.close(fig)
    base64_img = base64.b64encode(buf.getvalue()).decode('utf-8').replace('\n', '')
    return base64_img

# Students per program
def get_program_counts():
    computer_science_count = Student.objects.filter(program='Computer Science').count()
    data_science_count = Student.objects.filter(program='Data Science').count()
    cybersecurity_count = Student.objects.filter(program='Cybersecurity').count()
    it_count = Student.objects.filter(program='Information Technology').count()

    fig, ax = plt.subplots(figsize=(6, 4))
    chart = ax.bar(["Computer Science", "Data Science", "Cybersecurity", "Information Technology"], 
                   [computer_science_count, data_science_count, cybersecurity_count, it_count], color="#f2cc8f")
    ax.bar_label(chart)
    ax.set_title("Students per Program")
    ax.set_xlabel("Program")
    ax.set_ylabel("Number of Students")

    return {"program_count_image": fig_to_base64(fig),
            "computer_science_count": computer_science_count,
            "data_science_count": data_science_count,
            "cybersecurity_count": cybersecurity_count,
            "it_count": it_count
            }

# Students per academic year
def get_academic_years(request):
    year1_count = Student.objects.filter(academic_year=1).count()
    year2_count = Student.objects.filter(academic_year=2).count()
    year3_count = Student.objects.filter(academic_year=3).count()
    year4_count = Student.objects.filter(academic_year=4).count()

    labels = ['Year 1', 'Year 2', 'Year 3', 'Year 4']
    student_counts = [year1_count, year2_count, year3_count, year4_count]
    colors = ['#E07A5F', '#81B29A', '#3D405B', '#F2CC8F']

    fig, ax = plt.subplots(figsize=(6, 4))

    try:
        ax.pie(
            student_counts, 
            labels=labels, 
            colors=colors, 
            autopct='%1.1f%%', 
        )
    except Exception as e:
        messages.error(request, f"An error occurred!: {e}")


    ax.set_title('Students by Academic Years')
    ax.axis('equal')

    return {"academic_year_image": fig_to_base64(fig)}

# Attendance/overall score correlation
def get_attendance_score_correlation():
    attendance_percentages = Student.objects.order_by('student_id').values_list('attendance_percent', flat=True)
    scores = Student.objects.order_by('student_id').values_list('overall_score', flat=True)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.scatter(attendance_percentages, scores)
    ax.set_title('Attendance and Overall Score Correlation')
    ax.set_xlabel('Attendance')
    ax.set_ylabel('Overall Scores')
    return {"attendance_score_image": fig_to_base64(fig)}


# Helper method that dynamically populates dropdowns with values found in student dataset
def get_dropdown_context():
    programs = Student.objects.order_by('program').values_list('program', flat=True).distinct()
    academic_years = Student.objects.order_by('academic_year').values_list('academic_year', flat=True).distinct()
    grades = Student.objects.order_by('grade').values_list('grade', flat=True).distinct()
    return {
        'programs': programs,
        'academic_years': academic_years,
        'grades': grades,
    }


# Helper method to retrieve filtered students
def get_filtered_students(request):
    students = Student.objects.order_by('student_id')
    selected_program = request.GET.get('program', '')
    selected_year = request.GET.get('academic_year', '')
    selected_grade = request.GET.get('grade', '')

    # Necessary check as selected_year will be an empty string ("") if the user does not choose a value from the dropdown
    # Empty string will result in error
    if selected_year.isdigit():
        selected_year = int(selected_year)
    else:
        selected_year = None
    
    if selected_program:
        students = students.filter(program=selected_program)
    if selected_year is not None:
        students = students.filter(academic_year=selected_year)
    if selected_grade:
        students = students.filter(grade=selected_grade)

    return students


# Sorting helper methods
# Sort students by score, attendance, and study hours in descsending order (greatest to least)
def sort_students_by_score(students):
    return students.order_by('-overall_score')

def sort_students_by_attendance(students):
    return students.order_by('-attendance_percent')

def sort_students_by_study_hours(students):
    return students.order_by('-study_hours_per_week')