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
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>CAMU Schedule - Daily Class Timetable</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-QWTKZyjpPEjISv5WaRU9OFeRpok6YctnYmDr5pNlyT2bRjXh0JMhjY6hW+ALEwIH" crossorigin="anonymous">
</head>
<body class="d-flex flex-column min-vh-100 bg-body-tertiary">

  <!-- Navigation Bar -->
  <nav class="navbar navbar-expand-lg navbar-dark bg-primary shadow-sm">
    <div class="container">
      <a class="navbar-brand fw-bold" href="#">CAMU Schedule</a>
      <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarContent" aria-controls="navbarContent" aria-expanded="false" aria-label="Toggle navigation">
        <span class="navbar-toggler-icon"></span>
      </button>
      <div class="collapse navbar-collapse" id="navbarContent">
        <ul class="navbar-nav ms-auto mb-2 mb-lg-0">
          <li class="nav-item">
            <a class="nav-link active" aria-current="page" href="#timetable">Timetable</a>
          </li>
          <li class="nav-item">
            <a class="nav-link" href="#summary">Summary</a>
          </li>
        </ul>
      </div>
    </div>
  </nav>

  <!-- Main Content -->
  <main class="container my-4 flex-grow-1">
    <!-- Page Heading -->
    <header class="mb-4">
      <div class="d-flex flex-column flex-md-row justify-content-between align-items-md-center gap-2">
        <div>
          <h1 class="h3 fw-bold mb-1">Daily Class Timetable</h1>
          <p class="text-body-secondary mb-0">B.Tech Computer Science &amp; Engineering &bull; Semester V &bull; Monday</p>
        </div>
        <span class="badge text-bg-primary fs-6 align-self-start align-self-md-center">Academic Year 2026</span>
      </div>
    </header>

    <!-- Responsive Quick Info Cards -->
    <section id="summary" class="row g-3 mb-4">
      <div class="col-12 col-sm-6 col-lg-4">
        <div class="card border-0 shadow-sm h-100">
          <div class="card-body">
            <h2 class="h6 text-body-secondary text-uppercase mb-1">Total Classes</h2>
            <p class="h4 fw-bold mb-0">6 Periods</p>
          </div>
        </div>
      </div>
      <div class="col-12 col-sm-6 col-lg-4">
        <div class="card border-0 shadow-sm h-100">
          <div class="card-body">
            <h2 class="h6 text-body-secondary text-uppercase mb-1">Schedule Hours</h2>
            <p class="h4 fw-bold mb-0">09:00 AM - 04:00 PM</p>
          </div>
        </div>
      </div>
      <div class="col-12 col-lg-4">
        <div class="card border-0 shadow-sm h-100">
          <div class="card-body">
            <h2 class="h6 text-body-secondary text-uppercase mb-1">Section</h2>
            <p class="h4 fw-bold mb-0">CSE - A</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Timetable Card -->
    <section id="timetable" class="card border-0 shadow-sm">
      <div class="card-header bg-white py-3 d-flex justify-content-between align-items-center">
        <h2 class="h5 fw-semibold mb-0">Class Schedule</h2>
        <span class="badge text-bg-success">Regular Day</span>
      </div>
      <div class="card-body p-0">
        <div class="table-responsive">
          <table class="table table-bordered table-striped table-hover align-middle mb-0">
            <thead class="table-dark">
              <tr>
                <th scope="col">Period</th>
                <th scope="col">Time</th>
                <th scope="col">Course Code</th>
                <th scope="col">Subject</th>
                <th scope="col">Faculty</th>
                <th scope="col">Room</th>
                <th scope="col">Session Type</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <th scope="row">1</th>
                <td class="text-nowrap">09:00 AM - 09:50 AM</td>
                <td>CS301</td>
                <td>Web Technologies</td>
                <td>Dr. A. Sharma</td>
                <td>LH-201</td>
                <td><span class="badge text-bg-primary">Lecture</span></td>
              </tr>
              <tr>
                <th scope="row">2</th>
                <td class="text-nowrap">09:50 AM - 10:40 AM</td>
                <td>CS302</td>
                <td>Database Management Systems</td>
                <td>Prof. R. Nair</td>
                <td>LH-201</td>
                <td><span class="badge text-bg-primary">Lecture</span></td>
              </tr>
              <tr class="table-warning">
                <th scope="row">-</th>
                <td class="text-nowrap">10:40 AM - 11:00 AM</td>
                <td>-</td>
                <td colspan="4" class="fw-semibold text-center">Morning Break</td>
              </tr>
              <tr>
                <th scope="row">3</th>
                <td class="text-nowrap">11:00 AM - 11:50 AM</td>
                <td>CS303</td>
                <td>Operating Systems</td>
                <td>Dr. K. Menon</td>
                <td>LH-204</td>
                <td><span class="badge text-bg-primary">Lecture</span></td>
              </tr>
              <tr>
                <th scope="row">4</th>
                <td class="text-nowrap">11:50 AM - 12:40 PM</td>
                <td>CS304</td>
                <td>Computer Networks</td>
                <td>Prof. S. Verma</td>
                <td>LH-204</td>
                <td><span class="badge text-bg-info">Tutorial</span></td>
              </tr>
              <tr class="table-warning">
                <th scope="row">-</th>
                <td class="text-nowrap">12:40 PM - 01:30 PM</td>
                <td>-</td>
                <td colspan="4" class="fw-semibold text-center">Lunch Break</td>
              </tr>
              <tr>
                <th scope="row">5</th>
                <td class="text-nowrap">01:30 PM - 02:45 PM</td>
                <td>CS311</td>
                <td>Web Design Lab (Bootstrap)</td>
                <td>Dr. A. Sharma</td>
                <td>Lab-3</td>
                <td><span class="badge text-bg-success">Practical</span></td>
              </tr>
              <tr>
                <th scope="row">6</th>
                <td class="text-nowrap">02:45 PM - 04:00 PM</td>
                <td>CS312</td>
                <td>DBMS Lab</td>
                <td>Prof. R. Nair</td>
                <td>Lab-2</td>
                <td><span class="badge text-bg-success">Practical</span></td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>
  </main>

  <!-- Footer -->
  <footer class="bg-dark text-white py-3 mt-auto">
    <div class="container d-flex flex-column flex-sm-row justify-content-between align-items-center gap-2">
      <span class="small">&copy; 2026 CAMU Schedule. All rights reserved.</span>
      <span class="small fw-semibold">Prepared by: [Your Name]</span>
    </div>
  </footer>

  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js" integrity="sha384-YvpcrYf0tY3lHB60NNkmXc5s9fDVZLESaAA55NDzOxhy9GkcIdslK1eN7N6jIeHz" crossorigin="anonymous"></script>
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
