from django.db import models

LEAVE_TYPE_CHOICES = [
    ('annual', 'Annual Leave'),
    ('sick', 'Sick Leave'),
    ('casual', 'Casual Leave'),
    ('unpaid', 'Unpaid Leave'),
    ('maternity', 'Maternity Leave'),
    ('paternity', 'Paternity Leave'),
]

STATUS_CHOICES = [
    ('pending', 'Pending'),
    ('approved', 'Approved'),
    ('rejected', 'Rejected'),
]


class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100)
    annual_leave_balance = models.IntegerField(default=20)
    sick_leave_balance = models.IntegerField(default=10)
    casual_leave_balance = models.IntegerField(default=7)

    def __str__(self):
        return self.name


class LeaveRequest(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='leaves')
    leave_type = models.CharField(max_length=20, choices=LEAVE_TYPE_CHOICES)
    start_date = models.DateField()
    end_date = models.DateField()
    reason = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    applied_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    @property
    def days_count(self):
        delta = self.end_date - self.start_date
        return delta.days + 1

    def __str__(self):
        return f"{self.employee.name} - {self.leave_type} ({self.start_date})"

    class Meta:
        ordering = ['-applied_on']
