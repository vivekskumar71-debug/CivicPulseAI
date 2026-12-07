from rest_framework import serializers

from django.contrib.auth import get_user_model

from django.contrib.auth.password_validation import validate_password

User = get_user_model()

class UserRegistrationSerializer(serializers.ModelSerializer) :

    password = serializers.CharField(write_only=True,required=True,min_length=8)

    email = serializers.EmailField(required=True)

    class Meta :

        model = User
        
        fields = ['username','email','first_name','last_name','password',]

    def validate_password(self, value) :

        validate_password(value)

        return value

    def create(self, validated_data) :

        user = User.objects.create_user(
            
            username = validated_data['username'],
            
            email = validated_data['email'],
            
            first_name = validated_data.get('first_name', ''),
            
            last_name = validated_data.get('last_name', ''),
            
            password = validated_data['password'],
            
            role = 'citizen',
        )

        return user

class OfficerRegistrationSerializer(serializers.ModelSerializer) :

    password = serializers.CharField(write_only=True,required=True,min_length=8)

    email = serializers.EmailField(required=True)

    class Meta :

        model = User
        
        fields = ['username','email','first_name','last_name','password','authority',]

    def validate_password(self, value) :

        validate_password(value)

        return value

    def validate_authority(self, value) :

        if not value.is_active :
            
            raise serializers.ValidationError(
                "Select an active authority."
            )

        return value

    def create(self, validated_data) :

        officer = User.objects.create_user(

            username = validated_data['username'],
            
            email = validated_data['email'],
            
            first_name = validated_data.get('first_name', ''),
            
            last_name = validated_data.get('last_name', ''),
            
            password = validated_data['password'],
            
            role = 'officer',
            
            authority = validated_data['authority'],
            
            is_official_verified = True,
        )

        return officer