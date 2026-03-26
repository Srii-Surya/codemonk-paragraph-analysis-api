from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny

from .models import Paragraph
from users.models import User


class ParagraphView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        text = request.data.get("content")

        if not text:
            return Response(
                {"error": "Content is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # 🔥 Split paragraphs
        paragraphs = text.split("\n\n")

        saved_data = []

        # temporary user
        user = User.objects.first()

        for para in paragraphs:
            para = para.strip()

            if para:
                obj = Paragraph.objects.create(
                    user=user,
                    content=para
                )
                saved_data.append(obj.content)

        return Response(
            {
                "message": "Paragraphs saved successfully",
                "paragraphs": saved_data
            },
            status=status.HTTP_201_CREATED
        )