from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Employee, LeaveRequest
from .forms import EmployeeForm, LeaveRequestForm, LeaveStatusForm


# ── Dashboard ──────────────────────────────────────────────
def dashboard(request):
    total_employees = Employee.objects.count()
    total_leaves = LeaveRequest.objects.count()
    pending = LeaveRequest.objects.filter(status='pending').count()
    approved = LeaveRequest.objects.filter(status='approved').count()
    rejected = LeaveRequest.objects.filter(status='rejected').count()
    recent_leaves = LeaveRequest.objects.select_related('employee')[:5]
    return render(request, 'leaves_app/dashboard.html', {
        'total_employees': total_employees,
        'total_leaves': total_leaves,
        'pending': pending,
        'approved': approved,
        'rejected': rejected,
        'recent_leaves': recent_leaves,
    })


# ── Employee CRUD ───────────────────────────────────────────
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'leaves_app/employee_list.html', {'employees': employees})


def employee_create(request):
    form = EmployeeForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Employee added successfully.')
        return redirect('employee_list')
    return render(request, 'leaves_app/employee_form.html', {'form': form, 'title': 'Add Employee'})


def employee_edit(request, pk):
    emp = get_object_or_404(Employee, pk=pk)
    form = EmployeeForm(request.POST or None, instance=emp)
    if form.is_valid():
        form.save()
        messages.success(request, 'Employee updated.')
        return redirect('employee_list')
    return render(request, 'leaves_app/employee_form.html', {'form': form, 'title': 'Edit Employee'})


def employee_delete(request, pk):
    emp = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        emp.delete()
        messages.success(request, 'Employee deleted.')
        return redirect('employee_list')
    return render(request, 'leaves_app/confirm_delete.html', {'object': emp, 'type': 'Employee'})


# ── Leave Request CRUD ─────────────────────────────────────
def leave_list(request):
    status_filter = request.GET.get('status', '')
    leaves = LeaveRequest.objects.select_related('employee')
    if status_filter:
        leaves = leaves.filter(status=status_filter)
    return render(request, 'leaves_app/leave_list.html', {'leaves': leaves, 'status_filter': status_filter})


def leave_create(request):
    form = LeaveRequestForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Leave request submitted.')
        return redirect('leave_list')
    return render(request, 'leaves_app/leave_form.html', {'form': form, 'title': 'Apply for Leave'})


def leave_edit(request, pk):
    leave = get_object_or_404(LeaveRequest, pk=pk)
    form = LeaveRequestForm(request.POST or None, instance=leave)
    if form.is_valid():
        form.save()
        messages.success(request, 'Leave request updated.')
        return redirect('leave_list')
    return render(request, 'leaves_app/leave_form.html', {'form': form, 'title': 'Edit Leave Request'})


def leave_delete(request, pk):
    leave = get_object_or_404(LeaveRequest, pk=pk)
    if request.method == 'POST':
        leave.delete()
        messages.success(request, 'Leave request deleted.')
        return redirect('leave_list')
    return render(request, 'leaves_app/confirm_delete.html', {'object': leave, 'type': 'Leave Request'})


def leave_update_status(request, pk):
    leave = get_object_or_404(LeaveRequest, pk=pk)
    if request.method == 'POST':
        form = LeaveStatusForm(request.POST, instance=leave)
        if form.is_valid():
            form.save()
            messages.success(request, f'Status updated to {leave.get_status_display()}.')
            return redirect('leave_list')
    form = LeaveStatusForm(instance=leave)
    return render(request, 'leaves_app/leave_status.html', {'form': form, 'leave': leave})
