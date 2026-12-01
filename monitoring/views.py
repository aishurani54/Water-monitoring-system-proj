from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from .forms import WaterQualityForm, WaterImageForm
from .models import WaterQuality, WaterImage

from ultralytics import YOLO

from pathlib import Path
from django.conf import settings


model_path = Path(settings.BASE_DIR) / "ai" / "yolo11n.pt"

model = YOLO(model_path)

def register(request):

    if request.method == 'POST':

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            return render(
                request,
                'monitoring/register.html',
                {'error': 'Username already exists'}
            )

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        user.save()

        return redirect('login')

    return render(request, 'monitoring/register.html')


def user_login(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('dashboard')

        return render(
            request,
            'monitoring/login.html',
            {'error': 'Invalid username or password'}
        )

    return render(request, 'monitoring/login.html')


@login_required
def user_logout(request):

    logout(request)

    return redirect('login')


@login_required
def dashboard(request):

    records = WaterQuality.objects.filter(
        user=request.user
    ).order_by('date')

    total_tests = records.count()

    safe_tests = records.filter(
        result="SAFE"
    ).count()

    unsafe_tests = records.filter(
        result="UNSAFE"
    ).count()

    recent_records = records.order_by('-date')[:10]

    dates = []
    ph_values = []
    tds_values = []
    turbidity_values = []

    for record in records:

        dates.append(
            record.date.strftime("%d-%m-%Y")
        )

        ph_values.append(record.ph)
        tds_values.append(record.tds)
        turbidity_values.append(record.turbidity)

    return render(
        request,
        "monitoring/dashboard.html",
        {
            "total_tests": total_tests,
            "safe_tests": safe_tests,
            "unsafe_tests": unsafe_tests,
            "recent_records": recent_records,

            "dates": dates,
            "ph_values": ph_values,
            "tds_values": tds_values,
            "turbidity_values": turbidity_values,
        }
    )

@login_required
def water_quality(request):

    if request.method == "POST":

        form = WaterQualityForm(request.POST)

        if form.is_valid():

            water = form.save(commit=False)

            water.user = request.user

            # Water quality conditions
            if (
                6.5 <= water.ph <= 8.5
                and water.turbidity <= 5
                and water.tds <= 500
                and water.dissolved_oxygen >= 5
            ):
                water.result = "SAFE"
            else:
                water.result = "UNSAFE"

            water.save()

            return render(
                request,
                "monitoring/water_result.html",
                {"water": water}
            )

    else:
        form = WaterQualityForm()

    return render(
        request,
        "monitoring/water_quality.html",
        {"form": form}
    )
    
@login_required
def water_image(request):

    if request.method == "POST":

        form = WaterImageForm(request.POST, request.FILES)

        if form.is_valid():

            # Save uploaded image
            water_image = form.save(commit=False)

            water_image.user = request.user

            water_image.save()

            # Path of uploaded image
            image_path = water_image.image.path

            # Run YOLO
            results = model(image_path)

            detections = []

            # Process YOLO results
            for result in results:

                if result.boxes is not None:

                    for box in result.boxes:

                        class_id = int(box.cls[0])

                        confidence = float(box.conf[0])

                        class_name = result.names[class_id]

                        if confidence >= 0.25:

                            detections.append(
                                f"{class_name} "
                                f"({confidence * 100:.1f}%)"
                            )

            # Detection result text
            if detections:

                detection_result = ", ".join(detections)

            else:

                detection_result = "No objects detected"

            # Save result
            water_image.detection_result = detection_result

            water_image.save()

            # Generate image with bounding boxes
            result_image = results[0].plot()

            # Save annotated image
            annotated_folder = (
                Path(settings.MEDIA_ROOT)
                / "detected_images"
            )

            annotated_folder.mkdir(
                parents=True,
                exist_ok=True
            )

            annotated_filename = (
                f"detected_{water_image.id}.jpg"
            )

            annotated_path = (
                annotated_folder
                / annotated_filename
            )

            import cv2

            cv2.imwrite(
                str(annotated_path),
                result_image
            )

            # URL for annotated image
            annotated_url = (
                settings.MEDIA_URL
                + "detected_images/"
                + annotated_filename
            )

            return render(
                request,
                "monitoring/water_image_result.html",
                {
                    "water_image": water_image,
                    "annotated_url": annotated_url
                }
            )

    else:

        form = WaterImageForm()

    return render(
        request,
        "monitoring/water_image.html",
        {
            "form": form
        }
    )
    