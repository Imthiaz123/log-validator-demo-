from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .utils import detect_anomalies

class AnalyzeLogs(APIView):
    def post(self, request):
        content = request.data.get('content', '')
        report = detect_anomalies(content)
        return Response(report, status=status.HTTP_200_OK)
