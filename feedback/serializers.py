from rest_framework import serializers

from feedback.models import Review


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'member', 'fitness_class', 'rating', 'comment', 'created_at']
        read_only_fields = ['id', 'member', 'created_at']
