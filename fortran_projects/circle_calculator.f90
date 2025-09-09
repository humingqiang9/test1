program circle_area
    implicit none
    real :: radius, area
    real, parameter :: pi = 3.14159265
    
    write(*,*) 'Enter the radius of the circle:'
    read(*,*) radius
    
    if (radius <= 0.0) then
        write(*,*) 'Error: Radius must be a positive number'
        stop
    end if
    
    area = pi * radius * radius
    
    write(*,*) 'The area of the circle is:', area
    
end program circle_area