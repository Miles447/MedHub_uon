from django.shortcuts import render, get_object_or_404, redirect
from .models import Quiz

def quiz_list(request):
    quizzes = Quiz.objects.all()
    return render(request, 'quizzes/quiz_list.html', {'quizzes': quizzes})


def quiz_detail_page(request, pk, qnum):
    # Fetch the quiz
    quiz = get_object_or_404(Quiz, pk=pk)
    total_questions = quiz.questions.count()

    # Bound checking
    if qnum < 1 or qnum > total_questions:
        return redirect('quiz_detail_page', pk=quiz.pk, qnum=1)

    # Get the current question (zero-indexed)
    question = quiz.questions.all()[qnum - 1]

    # Calculate progress for the progress bar
    progress = int((qnum / total_questions) * 100)

    # Generate list of question numbers for "jump to" links
    question_numbers = list(range(1, total_questions + 1))

    # Handle form submission
    if request.method == "POST":
        selected = request.POST.get('answer')
        if selected:
            # You can store user answers here (session, DB, etc.)
            next_qnum = qnum + 1
            if next_qnum <= total_questions:
                return redirect('quiz_detail_page', pk=quiz.pk, qnum=next_qnum)
            else:
                return redirect('quiz_result', pk=quiz.pk)  # implement this view

    # Render the template
    return render(request, 'quizzes/quiz_question.html', {
        'quiz': quiz,
        'question': question,
        'qnum': qnum,
        'total_questions': total_questions,
        'progress': progress,
        'question_numbers': question_numbers
    })

def quiz_result(request, pk):
    quiz = get_object_or_404(Quiz, pk=pk)
    total_questions = quiz.questions.count()
    
    # Example: assume user_answers is stored in session
    user_answers = request.session.get(f'quiz_{pk}_answers', {})
    
    # Build a dict of correct answers
    correct_answers = {q.id: q.correct_option for q in quiz.questions.all()}
    
    score = sum(1 for qid, ans in user_answers.items() if correct_answers.get(int(qid)) == int(ans))
    
    return render(request, 'quizzes/quiz_result.html', {
        'quiz': quiz,
        'total_questions': total_questions,
        'score': score,
        'user_answers': user_answers,
        'correct_answers': correct_answers,
        'submitted': True,
        'question_numbers': list(range(1, total_questions + 1))
    })

def quiz_result(request, pk):
    quiz = get_object_or_404(Quiz, pk=pk)
    total_questions = quiz.questions.count()

    return render(request, 'quizzes/quiz_result.html', {
        'quiz': quiz,
        'total_questions': total_questions
    })