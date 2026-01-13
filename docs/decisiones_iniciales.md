1. Propósito del proyecto

Backend Django enfocado en alto volumen de datos, performance y decisiones técnicas.

2. Stack elegido

Python 3.x

Django

PostgreSQL

DRF (más adelante)

Redis / Celery (más adelante)

3. Dominio

Event

Registration (entidad crítica)

4. Supuestos

Alta lectura

Crecimiento constante

Reportes frecuentes

5. Fuera de alcance
  Frontend
  Auth avanzada
  Pagos


Modelos iniciales (concepto)

Event
  * id: PK
  * name: string
  * start_date: datetime
  * is_active: bool
  * created_at: datetime auto

Registration
  * id: PK
  * event: FK → Event
  * user: FK → User
  * status: enum (pending, confirmed, cancelled)
  * created_at: datetime auto