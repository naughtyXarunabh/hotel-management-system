from django.db import models
from django.contrib.auth import get_user_model
from phonenumber_field.modelfields import PhoneNumberField
from simple_history.models import HistoricalRecords
import uuid

User = get_user_model()

class Patient(models.Model):
    """
    Patient model with comprehensive medical information
    """
    BLOOD_GROUP_CHOICES = (
        ('A+', 'A+'), ('A-', 'A-'),
        ('B+', 'B+'), ('B-', 'B-'),
        ('AB+', 'AB+'), ('AB-', 'AB-'),
        ('O+', 'O+'), ('O-', 'O-'),
    )
    
    MARITAL_STATUS_CHOICES = (
        ('single', 'Single'),
        ('married', 'Married'),
        ('divorced', 'Divorced'),
        ('widowed', 'Widowed'),
    )
    
    # Primary Information
    patient_id = models.CharField(max_length=20, unique=True, editable=False)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='patient_profile')
    
    # Medical Information
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUP_CHOICES, blank=True)
    height = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True, help_text="Height in cm")
    weight = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True, help_text="Weight in kg")
    
    # Personal Details
    marital_status = models.CharField(max_length=20, choices=MARITAL_STATUS_CHOICES, blank=True)
    occupation = models.CharField(max_length=100, blank=True)
    
    # Insurance Information
    insurance_provider = models.CharField(max_length=100, blank=True)
    insurance_policy_number = models.CharField(max_length=50, blank=True)
    insurance_group_number = models.CharField(max_length=50, blank=True)
    insurance_expiry_date = models.DateField(blank=True, null=True)
    
    # Medical History
    allergies = models.TextField(blank=True, help_text="Known allergies and reactions")
    chronic_conditions = models.TextField(blank=True, help_text="Ongoing medical conditions")
    current_medications = models.TextField(blank=True, help_text="Current medications and dosages")
    family_medical_history = models.TextField(blank=True, help_text="Family medical history")
    
    # Registration Details
    registration_date = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    notes = models.TextField(blank=True, help_text="Additional notes about the patient")
    
    # Audit
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    history = HistoricalRecords()
    
    class Meta:
        db_table = 'patients'
        verbose_name = 'Patient'
        verbose_name_plural = 'Patients'
        ordering = ['-registration_date']
        indexes = [
            models.Index(fields=['patient_id']),
            models.Index(fields=['registration_date']),
            models.Index(fields=['is_active']),
        ]
    
    def save(self, *args, **kwargs):
        if not self.patient_id:
            # Generate patient ID: PAT-YYYY-NNNNNN
            from datetime import datetime
            year = datetime.now().year
            last_patient = Patient.objects.filter(
                patient_id__startswith=f'PAT-{year}'
            ).order_by('-patient_id').first()
            
            if last_patient:
                last_number = int(last_patient.patient_id.split('-')[-1])
                new_number = last_number + 1
            else:
                new_number = 1
            
            self.patient_id = f'PAT-{year}-{new_number:06d}'
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.patient_id} - {self.user.get_full_name()}"
    
    @property
    def age(self):
        return self.user.age
    
    @property
    def full_name(self):
        return self.user.get_full_name()
    
    @property
    def bmi(self):
        if self.height and self.weight:
            height_m = float(self.height) / 100  # Convert cm to meters
            return round(float(self.weight) / (height_m ** 2), 2)
        return None
    
    @property
    def bmi_category(self):
        bmi = self.bmi
        if bmi:
            if bmi < 18.5:
                return "Underweight"
            elif bmi < 25:
                return "Normal weight"
            elif bmi < 30:
                return "Overweight"
            else:
                return "Obese"
        return None


class MedicalRecord(models.Model):
    """
    Individual medical records for patient visits
    """
    VISIT_TYPES = (
        ('consultation', 'Consultation'),
        ('emergency', 'Emergency'),
        ('follow_up', 'Follow-up'),
        ('routine_checkup', 'Routine Checkup'),
        ('surgery', 'Surgery'),
        ('diagnostic', 'Diagnostic'),
    )
    
    record_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='medical_records')
    doctor = models.ForeignKey('doctors.Doctor', on_delete=models.SET_NULL, null=True, related_name='medical_records')
    
    # Visit Information
    visit_date = models.DateTimeField()
    visit_type = models.CharField(max_length=20, choices=VISIT_TYPES)
    chief_complaint = models.TextField(help_text="Patient's main concern or reason for visit")
    
    # Clinical Data
    symptoms = models.TextField(blank=True, help_text="Observed or reported symptoms")
    diagnosis = models.TextField(help_text="Medical diagnosis")
    treatment_plan = models.TextField(help_text="Prescribed treatment plan")
    
    # Vital Signs
    temperature = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True, help_text="°F")
    blood_pressure_systolic = models.IntegerField(blank=True, null=True, help_text="mmHg")
    blood_pressure_diastolic = models.IntegerField(blank=True, null=True, help_text="mmHg")
    heart_rate = models.IntegerField(blank=True, null=True, help_text="bpm")
    respiratory_rate = models.IntegerField(blank=True, null=True, help_text="breaths/min")
    oxygen_saturation = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True, help_text="%")
    
    # Prescriptions
    medications_prescribed = models.TextField(blank=True, help_text="Medications prescribed during this visit")
    
    # Follow-up
    follow_up_required = models.BooleanField(default=False)
    follow_up_date = models.DateField(blank=True, null=True)
    follow_up_instructions = models.TextField(blank=True)
    
    # Additional Information
    lab_tests_ordered = models.TextField(blank=True, help_text="Laboratory tests ordered")
    imaging_ordered = models.TextField(blank=True, help_text="Imaging studies ordered")
    referrals = models.TextField(blank=True, help_text="Referrals to specialists")
    
    # System Fields
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    history = HistoricalRecords()
    
    class Meta:
        db_table = 'medical_records'
        verbose_name = 'Medical Record'
        verbose_name_plural = 'Medical Records'
        ordering = ['-visit_date']
        indexes = [
            models.Index(fields=['patient', 'visit_date']),
            models.Index(fields=['doctor', 'visit_date']),
            models.Index(fields=['visit_type']),
        ]
    
    def __str__(self):
        return f"{self.patient.patient_id} - {self.visit_date.strftime('%Y-%m-%d')} - {self.visit_type}"
    
    @property
    def blood_pressure(self):
        if self.blood_pressure_systolic and self.blood_pressure_diastolic:
            return f"{self.blood_pressure_systolic}/{self.blood_pressure_diastolic}"
        return None


class PatientDocument(models.Model):
    """
    Store patient-related documents
    """
    DOCUMENT_TYPES = (
        ('id_proof', 'ID Proof'),
        ('insurance_card', 'Insurance Card'),
        ('medical_report', 'Medical Report'),
        ('lab_result', 'Lab Result'),
        ('prescription', 'Prescription'),
        ('imaging', 'Imaging Study'),
        ('consent_form', 'Consent Form'),
        ('other', 'Other'),
    )
    
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='documents')
    document_type = models.CharField(max_length=20, choices=DOCUMENT_TYPES)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    
    # File Information
    file = models.FileField(upload_to='patient_documents/')
    file_size = models.PositiveIntegerField(blank=True, null=True)  # in bytes
    mime_type = models.CharField(max_length=100, blank=True)
    
    # Metadata
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    upload_date = models.DateTimeField(auto_now_add=True)
    is_confidential = models.BooleanField(default=True)
    
    # Audit
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'patient_documents'
        verbose_name = 'Patient Document'
        verbose_name_plural = 'Patient Documents'
        ordering = ['-upload_date']
    
    def __str__(self):
        return f"{self.patient.patient_id} - {self.title}"
    
    def save(self, *args, **kwargs):
        if self.file:
            self.file_size = self.file.size
        super().save(*args, **kwargs)


class PatientAllergy(models.Model):
    """
    Detailed allergy information for patients
    """
    SEVERITY_CHOICES = (
        ('mild', 'Mild'),
        ('moderate', 'Moderate'),
        ('severe', 'Severe'),
        ('life_threatening', 'Life Threatening'),
    )
    
    ALLERGY_TYPES = (
        ('drug', 'Drug Allergy'),
        ('food', 'Food Allergy'),
        ('environmental', 'Environmental Allergy'),
        ('contact', 'Contact Allergy'),
        ('other', 'Other'),
    )
    
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='allergies')
    allergy_type = models.CharField(max_length=20, choices=ALLERGY_TYPES)
    allergen = models.CharField(max_length=200, help_text="Specific allergen (e.g., Penicillin, Peanuts)")
    severity = models.CharField(max_length=20, choices=SEVERITY_CHOICES)
    
    # Reaction Details
    symptoms = models.TextField(help_text="Symptoms experienced")
    onset_date = models.DateField(blank=True, null=True, help_text="When allergy was first identified")
    
    # Treatment
    treatment_required = models.TextField(blank=True, help_text="Treatment typically required")
    avoidance_instructions = models.TextField(blank=True, help_text="Instructions to avoid allergen")
    
    # Status
    is_active = models.BooleanField(default=True)
    verified_by_doctor = models.BooleanField(default=False)
    
    # Audit
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'patient_allergies'
        verbose_name = 'Patient Allergy'
        verbose_name_plural = 'Patient Allergies'
        unique_together = ['patient', 'allergen']
    
    def __str__(self):
        return f"{self.patient.patient_id} - {self.allergen} ({self.severity})"
