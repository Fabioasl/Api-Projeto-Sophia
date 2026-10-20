from rest_framework.response import Response
from rest_framework.views import APIView

from api.serializers.requisitos import RequisitosSerializer


class RequisitosView(APIView):
    def post(self, request):
        serializer = RequisitosSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        requisito = serializer.save()
        return Response(RequisitosSerializer(requisito).data, status=201)