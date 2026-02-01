from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import UserModel
from .serializers import UserSerializer

class UserAPI(APIView):

    def get(self, request, id=None):
        if id:
            try:
                user = UserModel.objects.get(id=id)
            except UserModel.DoesNotExist:
                return Response({"error": "Not Found"}, status=404)

            return Response(UserSerializer(user).data)

        user = UserModel.objects.all()
        return Response(UserSerializer(user, many=True).data)


    def post (self,request):
        #  data = {'post_request'}
        #  return Response(data)
        data=request.data.copy()

        serializer=UserSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=200)
        return Response(serializer.errors, status=404)

class Userupdate(APIView):
    def put(self, request, id):
        try:
            user = UserModel.objects.get(id=id)
        except UserModel.DoesNotExist:
            return Response({"error": "Not Found"}, status=404)

        data = request.data.copy()
        # if data.get("password"):
        #     data["password"] = make_password(data["password"])

        serializer = UserSerializer(user, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

class UserDelete(APIView):
    def delete(self, request, id):
        try:
            user = UserModel.objects.get(id=id)
        except UserModel.DoesNotExist:
            return Response({"error": "Not Found"}, status=404)

        user.delete()
        return Response({"message": "user Deleted"}, status=204)

class UserLogin(APIView):

    def post(self,request):
        
        email = request.data.get('email')
        print(email) #print on terminal
        password = request.data.get('password')
        user = UserModel.objects.get(email=email,password=password)
        print(user)
        if customer:
            serializer = UserSerializer(user)
            print(serializer)
            return Response({"message" : "login successful"})
        return Response({"error" : "invalid credentials"},status=400)
