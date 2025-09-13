program circle_area
    implicit none
    real :: radius, area
    real, parameter :: pi = 3.14159265
    
    write(*,*) 'Enter the radius of the circle:'
    read(*,*) radius
    
    area = pi * radius * radius
    
    write(*,*) 'The area of the circle is:', area
    
end program circle_area