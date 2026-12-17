# Ex08 CAMU Schedule using Bootstrap
## Date:26/11//2026

## AIM:
To design a responsive and visually appealing CAMU Schedule using Bootstrap.

## DESIGN STEPS:

### Step 1:
Clone the repository from GitHub.

### Step 2:
Create Django Admin project.

### Step 3:
Create a New App under the Django Admin project.

### Step 4:
Add the Bootstrap CDN link inside the ```<head>``` section.

### Step 5:
Insert a table element with Bootstrap table classes.

### Step 6:
Construct the complete table.

### Step 7:
Add a header/footer displaying copyright information.

### Step 8:
Publish the website in the LocalHost.

## PROGRAM :

### `gops/myapp/templates/myapp/index.html`
```html
<!DOCTYPE html>
<html lang="en">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>CAMU Schedule | Daily Class Timetable</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css">
</head>

<body>
  <header>
    <nav class="navbar navbar-expand-lg navbar-dark bg-primary">
      <div class="container">
        <a href="#" class="navbar-brand fw-bold">CAMU Schedule</a>
        <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#mainNav" aria-controls="mainNav" aria-expanded="false" aria-label="Toggle navigation">
          <span class="navbar-toggler-icon"></span>
        </button>

        <div class="collapse navbar-collapse" id="mainNav">
          <ul class="navbar-nav ms-auto">
            <li class="nav-item"><a href="#timetable" class="nav-link active">Timetable</a></li>
            <li class="nav-item"><a href="#courses" class="nav-link">Courses</a></li>
          </ul>
        </div>
      </div>
    </nav>
  </header>

  <main class="container my-4">
    <section class="mb-4">
      <h1 class="h2 fw-bold">Daily Class Timetable</h1>
      <p class="text-muted mb-0">B.Tech Computer Science and Engineering &bull; Semester V &bull; Monday</p>
    </section>

    <section id="timetable">
      <div class="table-responsive">
        <table class="table table-bordered table-striped table-hover align-middle">
          <thead class="table-dark">
            <tr>
              <th>Period</th>
              <th>Time</th>
              <th>Course Code</th>
              <th>Course Name</th>
              <th>Faculty</th>
              <th>Room</th>
              <th>Session</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>1</td>
              <td>08:30 AM - 09:20 AM</td>
              <td>CS301</td>
              <td>Web Technologies</td>
              <td>Dr. A. Sharma</td>
              <td>LH-201</td>
              <td><span class="badge bg-primary">Lecture</span></td>
            </tr>
            <tr>
              <td>2</td>
              <td>09:25 AM - 10:15 AM</td>
              <td>CS302</td>
              <td>Database Management Systems</td>
              <td>Prof. R. Nair</td>
              <td>LH-201</td>
              <td><span class="badge bg-primary">Lecture</span></td>
            </tr>
            <tr class="table-warning">
              <td>-</td>
              <td>10:15 AM - 10:35 AM</td>
              <td>-</td>
              <td colspan="4" class="fw-semibold text-center">Morning Break</td>
            </tr>
            <tr>
              <td>3</td>
              <td>10:35 AM - 11:25 AM</td>
              <td>CS303</td>
              <td>Operating Systems</td>
              <td>Dr. K. Menon</td>
              <td>LH-204</td>
              <td><span class="badge bg-primary">Lecture</span></td>
            </tr>
            <tr>
              <td>4</td>
              <td>11:30 AM - 12:20 PM</td>
              <td>CS304</td>
              <td>Computer Networks</td>
              <td>Prof. S. Verma</td>
              <td>LH-204</td>
              <td><span class="badge bg-info text-dark">Tutorial</span></td>
            </tr>
            <tr class="table-warning">
              <td>-</td>
              <td>12:20 PM - 01:15 PM</td>
              <td>-</td>
              <td colspan="4" class="fw-semibold text-center">Lunch Break</td>
            </tr>
            <tr>
              <td>5</td>
              <td>01:15 PM - 02:05 PM</td>
              <td>CS305</td>
              <td>Software Engineering</td>
              <td>Dr. M. Patel</td>
              <td>LH-105</td>
              <td><span class="badge bg-primary">Lecture</span></td>
            </tr>
            <tr>
              <td>6</td>
              <td>02:10 PM - 04:00 PM</td>
              <td>CS311</td>
              <td>Web Design Lab</td>
              <td>Dr. A. Sharma</td>
              <td>Lab-3</td>
              <td><span class="badge bg-success">Practical</span></td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <section id="courses" class="mt-4">
      <div class="alert alert-light border" role="alert">
        <strong>Note:</strong> All classes follow the regular weekday timetable unless notified otherwise.
      </div>
    </section>
  </main>

  <footer class="bg-dark text-white py-3 mt-5">
    <div class="container text-center">
      <p class="mb-0">&copy; 2026 CAMU Schedule | Vijayanand</p>
    </div>
  </footer>

  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>

</html>
```

### `gops/myapp/views.py`
```python
from django.shortcuts import render


def schedule(request):
    """Render the responsive Bootstrap CAMU Schedule timetable page."""
    return render(request, 'myapp/index.html')
```

### `gops/myapp/urls.py`
```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.schedule, name='schedule'),
]
```

### `gops/gops/urls.py`
```python
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('myapp.urls')),
]
```

## OUTPUT:

![CAMU Schedule Output](output.png)


## RESULT:
A responsive and visually appealing CAMU Schedule web page using Bootstrap is designed successfully.
