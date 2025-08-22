from rest_framework import serializers
from .models import TouristDestination, DestinationImage

class DestinationImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = DestinationImage
        fields = ['id', 'image']

class TouristDestinationSerializer(serializers.ModelSerializer):
    images = DestinationImageSerializer(many=True, read_only=True)

    class Meta:
        model = TouristDestination
        fields = [
            'id', 'name', 'state', 'district', 'description',
            'weather', 'google_map_link', 'images'
        ]

    def create(self, validated_data):
        request = self.context.get('request')
        images_data = request.FILES.getlist('images') if request else []
        destination = TouristDestination.objects.create(**validated_data)
        for image in images_data:
            DestinationImage.objects.create(destination=destination, image=image)
        return destination