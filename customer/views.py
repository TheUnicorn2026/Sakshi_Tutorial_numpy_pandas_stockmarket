from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import CustomerModel
from .serializers import CustomerSerializer

class CustomerAPI(APIView):

    def get(self, request, id=None):
        if id:
            try:
                customer = CustomerModel.objects.get(id=id)
            except CustomerModel.DoesNotExist:
                return Response({"error": "Not Found"}, status=404)

            return Response(CustomerSerializer(customer).data)

        customers = CustomerModel.objects.all()
        return Response(CustomerSerializer(customers, many=True).data)


    def post (self,request):
        #  data = {'post_request'}
        #  return Response(data)
        data=request.data.copy()

        serializer=CustomerSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=200)
        return Response(serializer.errors, status=404)

class Customerupdate(APIView):
    def put(self, request, id):
        try:
            customer = CustomerModel.objects.get(id=id)
        except CustomerModel.DoesNotExist:
            return Response({"error": "Not Found"}, status=404)

        data = request.data.copy()
        # if data.get("password"):
        #     data["password"] = make_password(data["password"])

        serializer = CustomerSerializer(customer, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

class CustomerDelete(APIView):
    def delete(self, request, id):
        try:
            customer = CustomerModel.objects.get(id=id)
        except CustomerModel.DoesNotExist:
            return Response({"error": "Not Found"}, status=404)

        customer.delete()
        return Response({"message": "Customer Deleted"}, status=204)

class CustomerLogin(APIView):

    def post(self,request):
        
        email = request.data.get('email')
        print(email) #print on terminal
        password = request.data.get('password')
        customer = CustomerModel.objects.get(email=email,password=password)
        print(customer)
        if customer:
            serializer = CustomerSerializer(customer)
            print(serializer)
            return Response({"message" : "login successful"})
        return Response({"error" : "invalid credentials"},status=400)
