from rest_framework import serializers

from .models import Album


class AlbumSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source="author.username")
    class Meta:
        model = Album
        fields = "__all__"