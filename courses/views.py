from django.shortcuts import render, redirect
from .models import Subject, Course, Content, Module
from django.views.generic import ListView, DetailView, TemplateView
from .forms import SubjectForm, CourseForm, ContentForm, ModuleForm, TextForm
from django.contrib import messages
from django.db import IntegrityError
from django.utils.text import slugify
from django.contrib.contenttypes.models import ContentType


# Create your views here.
def AddCourseView(request):
    if request.method == 'POST':
        subject_form = SubjectForm(request.POST)
        course_form = CourseForm(request.POST, request.FILES)
        module_form = ModuleForm(request.POST)
        text_form = TextForm(request.POST)

        if subject_form.is_valid() and course_form.is_valid() and module_form.is_valid() and text_form.is_valid():
            try:
                # Handle Subject creation/retrieval
                subject = subject_form.save(commit=False)
                subject_title = subject.title
                subject_slug = slugify(subject_title)
                subject, created = Subject.objects.get_or_create(
                    title=subject_title, 
                    defaults={'slug': subject_slug}
                )

                if not created:
                    # Ensure the slug is unique by appending a number if necessary
                    unique_slug = subject_slug
                    num = 1
                    while Subject.objects.filter(slug=unique_slug).exclude(pk=subject.pk).exists():
                        unique_slug = f'{subject_slug}-{num}'
                        num += 1
                    subject.slug = unique_slug
                    subject.save()

                # Create and save the course
                course = course_form.save(commit=False)
                course.owner = request.user  # Set the owner to the current logged-in user
                course.subject = subject  # Assign the Subject instance to the Course
                course.slug = slugify(course.title)
                course.save()

                # Create and save the module instance
                module = module_form.save(commit=False)
                module.course = course
                if not module.order:
                    module.order = Module.objects.filter(course=course).count()
                module.save()

                # Create and save the text content
                text_content = text_form.save(commit=False)
                text_content.owner = request.user
                text_content.save()

                # Create and save the Content instance linking to the text
                content_type = ContentType.objects.get_for_model(text_content)
                content = Content.objects.create(
                    module=module,
                    content_type=content_type,
                    object_id=text_content.id,
                    order=Content.objects.filter(module=module).count()
                )

                messages.success(request, 'Course created successfully!')
                return redirect('courses')
                
            except IntegrityError as e:
                if 'slug' in str(e):
                    messages.error(request, 'A course with the same slug already exists. Please use a different title.')
                else:
                    messages.error(request, 'An error occurred while saving the course.')
            except Exception as e:
                messages.error(request, f'An unexpected error occurred: {str(e)}')

    else:
        subject_form = SubjectForm()
        course_form = CourseForm()
        module_form = ModuleForm()
        text_form = TextForm()

    context = {
        'subject_form': subject_form,
        'course_form': course_form,
        'module_form': module_form,
        'file_form': text_form,  # Using text_form as file_form for template compatibility
    }

    return render(request, 'courses/add_course.html', context)

class CourseListView(ListView):
    model=Course
    template_name='courses/courses.html'
    context_object_name='courses'
    ordering=['-created']

class CourseDetailView(DetailView):
    model=Course
    template_name='courses/course_detail.html'
    
class ModuleDetailView(DetailView):
    model=Module
    template_name='courses/module_detail.html'

def SearchView(request):
    if request.method == 'POST':
        search_name = request.POST.get('search')
        results = Course.objects.filter(title__contains=search_name)
        context = {
            'results':results
        }
        return render(request,'courses/search_result.html', context)