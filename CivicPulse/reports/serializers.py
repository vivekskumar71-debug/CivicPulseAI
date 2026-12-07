from rest_framework import serializers

from PIL import Image

from .models import Report

class ReportSerializer(serializers.ModelSerializer) :

    def validate_image(self, value ) :

        max_size = 5 * 1024 * 1024

        if value.size > max_size :

            raise serializers.ValidationError(
                "Image size cannot exceed 5 MB."
                )

        allowed_types = ['image/jpeg', 'image/png', 'image/webp']

        try :

            image = Image.open(value)

            image.verify()

            value.seek(0)

            if image.format not in ['JPEG', 'PNG', 'WEBP'] :

                raise serializers.ValidationError(
                    "Only JPEG, PNG and WebP images are allowed."
                )

        except serializers.ValidationError :

            raise

        except Exception :

            raise serializers.ValidationError(
                "Please upload a valid image file."
            )

        if value.content_type not in allowed_types :

            raise serializers.ValidationError(
                "Only JPEG, PNG and WebP images are allowed."
            )

        return value

    def validate_latitude(self, value) :

        if value is not None and not -90 <= value <= 90 :

            raise serializers.ValidationError(
                "Latitude must be between -90 and 90."
            )

        return value


    def validate_longitude(self, value) :

        if value is not None and not -180 <= value <= 180 :

            raise serializers.ValidationError(
                "Longitude must be between -180 and 180."
            )

        return value

        def validate(self, attrs) :

            latitude = attrs.get('latitude')
            
            longitude = attrs.get('longitude')

            if (latitude is None) != (longitude is None) :

                raise serializers.ValidationError(
                    "Both latitude and longitude must be provided together."
                )

            return attrs

    class Meta :
  
        model = Report
  
        fields = [

            'id',
            'title',
            'description',
            'category',
            'image',
            'location',
            'latitude',
            'longitude',
        ]

class CitizenReportDetailSerializer(serializers.ModelSerializer) :

    class Meta :

        model = Report

        fields = [
            'id',
            'title',
            'description',
            'category',
            'image',
            'location',
            'latitude',
            'longitude',
            'status',
            'ai_summary',
            'ai_image_observations',
            'ai_analysis_status',
            'ai_priority',
            'created_at',
            'updated_at',
        ]

class OfficerReportUpdateSerializer(serializers.ModelSerializer) :
    
    class Meta :

        model = Report
        
        fields = [
            'status',
            'priority',
        ]

class AdminReportAssignSerializer(serializers.ModelSerializer) :
    
    class Meta :

        model = Report
        
        fields = ['assigned_officer']

        extra_kwargs = {
            'assigned_officer': {'allow_null': True, 'required': False}
        }

    def validate_assigned_officer(self, value) :

        if value is None :

            return value

        if value.role != 'officer' or not value.is_official_verified:

            raise serializers.ValidationError(
                "Select a verified officer."
            )

        report = self.instance

        if not report.authority :

            raise serializers.ValidationError(
                "Assign an authority to the complaint first."
            )

        if value.authority != report.authority :

            raise serializers.ValidationError(
                "This officer does not belong to the complaint's authority."
            )

        return value

class AdminReportAuthoritySerializer(serializers.ModelSerializer) :

    class Meta :

        model = Report

        fields = ['authority']

    def validate_authority(self, value) :

        if not value.is_active :

            raise serializers.ValidationError(
                "Select an active authority."
            )

        return value

class OfficerReportSerializer(serializers.ModelSerializer) :
    
    class Meta :

        model = Report
        
        fields = [
            'id',
            'title',
            'description',
            'category',
            'image',
            'location',
            'latitude',
            'longitude',
            'status',
            'ai_summary',
            'ai_image_observations',
            'ai_analysis_status',
            'ai_priority',
            'priority',
            'service_category',
            'ai_recommended_service_category',
            'authority',
            'created_at',
        ]

class AdminReportSerializer(serializers.ModelSerializer) :
    
    class Meta :
    
        model = Report
    
        fields = [
            'id',
            'user',
            'title',
            'description',
            'category',
            'image',
            'location',
            'latitude',
            'longitude',
            'status',
            'ai_summary',
            'ai_image_observations',
            'ai_analysis_status',
            'ai_priority',
            'priority',
            'service_category',
            'ai_recommended_service_category',
            'authority',
            'assigned_officer',
            'created_at',
            'updated_at',
        ]