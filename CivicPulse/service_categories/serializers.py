from rest_framework import serializers

from .models import OfficerServiceArea


class OfficerServiceAreaSerializer(serializers.ModelSerializer) :

    class Meta :
    
        model = OfficerServiceArea
    
        fields = ['id', 'polygon', 'created_at', 'updated_at']
    
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_polygon(self, value) :

        if not isinstance(value, dict) :

            raise serializers.ValidationError("Polygon must be a GeoJSON object.")

        if value.get('type') != 'Feature' :

            raise serializers.ValidationError("Invalid GeoJSON feature.")

        geometry = value.get('geometry')

        if not isinstance(geometry, dict) or geometry.get('type') != 'Polygon' :
            
            raise serializers.ValidationError("A polygon geometry is required.")

        coordinates = geometry.get('coordinates')

        if not isinstance(coordinates, list) or not coordinates :

            raise serializers.ValidationError("Polygon coordinates are required.")

        return value
