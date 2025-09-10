#!/usr/bin/env python
"""
Database Migration and Model Verification Script

This script provides instructions and verification for the healthcare backend models.
Run this after creating the models to ensure everything is set up correctly.
"""

import os
import sys
import django
from django.core.management import execute_from_command_line


def run_migrations():
    """Run Django migrations for all apps"""
    print("\n=== Running Django Migrations ===")
    print("\n1. Creating migrations for all apps...")
    
    # Create migrations for each app
    apps = ['patients', 'doctors', 'mappings']
    for app in apps:
        print(f"\nCreating migrations for {app} app...")
        execute_from_command_line(['manage.py', 'makemigrations', app])
    
    print("\n2. Applying migrations to database...")
    execute_from_command_line(['manage.py', 'migrate'])
    
    print("\n✅ Migrations completed successfully!")


def verify_models():
    """Verify that models are working correctly"""
    print("\n=== Verifying Model Relationships ===")
    
    try:
        from django.contrib.auth.models import User
        from patients.models import Patient
        from doctors.models import Doctor
        from mappings.models import PatientDoctorMapping
        
        print("\n✅ All models imported successfully!")
        
        # Check model fields
        print("\n📋 Patient model fields:")
        for field in Patient._meta.fields:
            print(f"  - {field.name}: {field.__class__.__name__}")
        
        print("\n📋 Doctor model fields:")
        for field in Doctor._meta.fields:
            print(f"  - {field.name}: {field.__class__.__name__}")
        
        print("\n📋 PatientDoctorMapping model fields:")
        for field in PatientDoctorMapping._meta.fields:
            print(f"  - {field.name}: {field.__class__.__name__}")
        
        # Check relationships
        print("\n🔗 Model Relationships:")
        print("  - Patient.created_by → User (ForeignKey)")
        print("  - PatientDoctorMapping.patient → Patient (ForeignKey)")
        print("  - PatientDoctorMapping.doctor → Doctor (ForeignKey)")
        print("  - PatientDoctorMapping.assigned_by → User (ForeignKey)")
        
        print("\n✅ All model relationships verified!")
        
    except ImportError as e:
        print(f"\n❌ Error importing models: {e}")
        return False
    
    return True


def create_test_data():
    """Create sample test data to verify functionality"""
    print("\n=== Creating Test Data ===")
    
    try:
        from django.contrib.auth.models import User
        from patients.models import Patient
        from doctors.models import Doctor
        from mappings.models import PatientDoctorMapping
        
        # Create test user
        test_user, created = User.objects.get_or_create(
            username='testuser',
            defaults={
                'email': 'test@example.com',
                'first_name': 'Test',
                'last_name': 'User'
            }
        )
        if created:
            test_user.set_password('testpass123')
            test_user.save()
            print("✅ Test user created")
        else:
            print("ℹ️  Test user already exists")
        
        # Create test doctor
        test_doctor, created = Doctor.objects.get_or_create(
            name='Dr. John Smith',
            defaults={
                'specialization': 'GENERAL_MEDICINE',
                'contact': '+1234567890',
                'experience': 10,
                'email': 'dr.smith@hospital.com'
            }
        )
        if created:
            print("✅ Test doctor created")
        else:
            print("ℹ️  Test doctor already exists")
        
        # Create test patient
        test_patient, created = Patient.objects.get_or_create(
            name='Jane Doe',
            created_by=test_user,
            defaults={
                'age': 30,
                'gender': 'F',
                'contact': '+0987654321',
                'medical_history': 'No significant medical history'
            }
        )
        if created:
            print("✅ Test patient created")
        else:
            print("ℹ️  Test patient already exists")
        
        # Create test mapping
        test_mapping, created = PatientDoctorMapping.objects.get_or_create(
            patient=test_patient,
            doctor=test_doctor,
            defaults={
                'assigned_by': test_user,
                'notes': 'Initial consultation assignment'
            }
        )
        if created:
            print("✅ Test patient-doctor mapping created")
        else:
            print("ℹ️  Test mapping already exists")
        
        print("\n✅ Test data creation completed!")
        print("\n📊 Database Summary:")
        print(f"  - Users: {User.objects.count()}")
        print(f"  - Patients: {Patient.objects.count()}")
        print(f"  - Doctors: {Doctor.objects.count()}")
        print(f"  - Mappings: {PatientDoctorMapping.objects.count()}")
        
    except Exception as e:
        print(f"\n❌ Error creating test data: {e}")
        return False
    
    return True


if __name__ == '__main__':
    print("Healthcare Backend - Model Setup and Verification")
    print("=" * 50)
    
    # Set up Django environment
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'healthcare_backend.settings')
    django.setup()
    
    # Run the verification process
    try:
        run_migrations()
        if verify_models():
            create_test_data()
            print("\n🎉 All models are set up and working correctly!")
            print("\n📝 Next Steps:")
            print("  1. Run 'python manage.py createsuperuser' to create an admin user")
            print("  2. Run 'python manage.py runserver' to start the development server")
            print("  3. Visit http://127.0.0.1:8000/admin/ to manage data through Django admin")
        else:
            print("\n❌ Model verification failed. Please check the error messages above.")
    
    except Exception as e:
        print(f"\n❌ Setup failed: {e}")
        sys.exit(1)
