from rest_framework.views import APIView

from rest_framework.response import Response

from django.contrib.auth import authenticate

from rest_framework_simplejwt.tokens import RefreshToken

from .serializers import UserRegistrationSerializer,OfficerRegistrationSerializer

from .permissions import IsAdmin

from rest_framework import status

from .utils import send_email

class UserRegistrationView(APIView) :

    serializer_class = UserRegistrationSerializer

    def post(self, request, *args, **kwargs):

        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid() :

            user = serializer.save()

            context = {
                'name': user.first_name or user.username
            }

            try :

                send_email(
                    user.email,
                    'Welcome to CivicPulse AI',
                    context,
                    'emails/welcome_email.html'
                )

            except Exception as error :

                print("Welcome email sending failed:", error)

            data = {
                'msg': 'Account created successfully',
                'username': user.username
            }

            return Response(data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=400)

class UserLoginView(APIView) :

    def post(self, request, *args, **kwargs) :

        username = request.data.get('username')

        password = request.data.get('password')

        user = authenticate(username=username, password=password)

        if user :

            if user.role == 'officer' and not user.is_official_verified :

                data = {'msg': 'Your officer account is not verified yet.'}

                return Response(data, status=403)

            refresh_token = RefreshToken.for_user(user)

            access_token = refresh_token.access_token

            data = {
                'msg': 'Login successful',
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'role': user.role,
                    'first_name': user.first_name,
                    'last_name': user.last_name,
                },
                'refresh_token': str(refresh_token),
                'access_token': str(access_token),
                }
            
            return Response(data, status=200)

        data = {'msg': 'Invalid username or password'}

        return Response(data, status=400)

class OfficerRegistrationView(APIView) :

    serializer_class = OfficerRegistrationSerializer

    permission_classes = [IsAdmin]

    def post(self, request, *args, **kwargs) :

        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid() :
            
            officer = serializer.save()

            context = {
                'name': officer.first_name or officer.username
                }

            try :

                send_email(
                    officer.email,
                    'Welcome to CivicPulse AI - Official Account',
                    context,
                    'emails/officer_welcome_email.html'
                )

            except Exception as error :

                print("Officer welcome email sending failed:", error)

            data = {
                'msg': 'Officer account created successfully',
                'username': officer.username
            }

            return Response(data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=400) 