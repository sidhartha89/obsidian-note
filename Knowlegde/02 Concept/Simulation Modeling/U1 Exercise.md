### Exercise

#### 1. Name several entities, attributes, activities, events, and state variables for the following systems: 
>(a) A cafeteria
   (b) A grocery store 
   (c) A laundromat 
   (d) A fast-food restaurant 
   (e) A hospital emergency room 
   (f) A taxicab company with 10 taxis 
   (g) An automobile assembly line**

| Term               | Meaning                                                                     | Example (Cafeteria)         |
| ------------------ | --------------------------------------------------------------------------- | --------------------------- |
| **Entity**         | An object that moves through or interacts with the system.                  | Customer                    |
| **Attribute**      | A property or characteristic of an entity.                                  | Customer's name, order type |
| **Activity**       | An operation that takes some amount of time.                                | Preparing food              |
| **Event**          | An instantaneous occurrence that changes the system's state.                | Customer arrives            |
| **State variable** | A variable that describes the condition of the system at a particular time. | Number of customers waiting |


**(a) A Cafeteria**

|Category|Examples|
|---|---|
|**Entities**|Customers, employees, food items, tables|
|**Attributes**|Customer ID, order type, arrival time, employee ID, table capacity|
|**Activities**|Ordering food, preparing food, serving customers, eating, cleaning tables|
|**Events**|Customer arrives, order is placed, food preparation finishes, customer leaves|
|**State variables**|Number of customers waiting, number of occupied tables, number of available employees, number of pending orders|

**(b) A Grocery Store**

| Category            | Examples                                                                                                                 |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| **Entities**        | Customers, cashiers, shopping carts, products                                                                            |
| **Attributes**      | Customer ID, product price, product quantity, cashier ID, arrival time                                                   |
| **Activities**      | Shopping, scanning products, billing, payment processing, restocking shelves                                             |
| **Events**          | Customer enters, customer joins checkout queue, billing starts, payment completes, customer exits                        |
| **State variables** | Number of customers in the store, number of customers waiting at checkout, available checkout counters, inventory levels |

**(c) A Laundromat**

| Category            | Examples                                                                                                                 |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| **Entities**        | Customers, washing machines, dryers, clothes                                                                             |
| **Attributes**      | Customer ID, machine capacity, washing duration, clothing quantity, machine status                                       |
| **Activities**      | Washing clothes, drying clothes, loading machines, unloading clothes, folding clothes                                    |
| **Events**          | Customer arrives, washing starts, washing finishes, drying starts, customer leaves                                       |
| **State variables** | Number of customers waiting, number of available washing machines, number of occupied dryers, number of customers inside |

**(d) A Fast-Food Restaurant**

| Category            | Examples                                                                                                         |
| ------------------- | ---------------------------------------------------------------------------------------------------------------- |
| **Entities**        | Customers, employees, food orders, food items, delivery drivers                                                  |
| **Attributes**      | Customer ID, order number, order type, food quantity, preparation time                                           |
| **Activities**      | Taking orders, preparing food, cooking, packaging, delivering orders                                             |
| **Events**          | Customer arrives, order is placed, food preparation starts, order is completed, order is delivered               |
| **State variables** | Number of customers waiting, number of pending orders, number of available employees, number of completed orders |

**(e) A Hospital Emergency Room**

| Category            | Examples                                                                                                                 |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| **Entities**        | Patients, doctors, nurses, hospital beds, medical equipment                                                              |
| **Attributes**      | Patient ID, arrival time, severity level, patient age, doctor specialization                                             |
| **Activities**      | Patient registration, medical examination, diagnosis, treatment, patient admission                                       |
| **Events**          | Patient arrives, registration completes, examination begins, treatment finishes, patient is discharged                   |
| **State variables** | Number of patients waiting, number of available doctors, number of occupied beds, number of patients receiving treatment |

**(f) A Taxicab Company with 10 Taxis**

| Category            | Examples                                                                                                                                           |
| ------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Entities**        | Taxis, passengers, drivers, booking requests                                                                                                       |
| **Attributes**      | Taxi ID, driver ID, taxi location, passenger destination, fare, passenger count                                                                    |
| **Activities**      | Waiting for bookings, travelling to pickup location, transporting passengers, refueling, maintenance                                               |
| **Events**          | Passenger requests taxi, taxi is assigned, taxi picks up passenger, trip completes, taxi becomes available                                         |
| **State variables** | Number of available taxis, number of occupied taxis, number of taxis waiting for passengers, number of pending requests, locations of all 10 taxis |

**Important:** Since the company has 10 taxis, the number of available and occupied taxis must satisfy:

$N_{\text{available}} + N_{\text{occupied}} + N_{\text{other}} = 10$

Here, $N_{\text{other}}$ represents taxis undergoing maintenance or otherwise unavailable.

**(g) An Automobile Assembly Line**

| Category            | Examples                                                                                                                                             |
| ------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Entities**        | Car bodies, engines, wheels, workers, assembly machines                                                                                              |
| **Attributes**      | Vehicle ID, engine type, car model, assembly time, machine capacity                                                                                  |
| **Activities**      | Welding, painting, engine installation, wheel fitting, quality inspection                                                                            |
| **Events**          | Car body enters assembly line, welding completes, painting completes, engine is installed, vehicle passes inspection                                 |
| **State variables** | Number of vehicles in the assembly line, number of completed vehicles, number of busy machines, number of idle workers, number of defective vehicles |



#### 2. A simulation of a major traffic intersection is to be conducted, with the objective of improving the current traffic flow. Provide three iterations, in increasing order of complexity, of steps 1 and 2 in the simulation process of Figure 3.

***Iteration 1: Basic Simulation (Low Complexity)***

**1. Problem Formulation**

The major traffic intersection experiences traffic congestion, resulting in vehicle delays and long queues. A simulation study will be conducted to understand the existing traffic flow and identify possible improvements.

**2. Objectives and Overall Project Plan**

- Determine the average waiting time of vehicles.
- Identify the average queue length at the intersection.
- Examine the traffic flow under the existing signal timing.
- Develop a basic simulation model of the intersection.
- Suggest improvements to reduce traffic congestion.

**Scope:** Consider only vehicles and existing traffic signal timings.

***Iteration 2: Detailed Traffic Simulation (Medium Complexity)***

**1. Problem Formulation**

The intersection experiences congestion due to varying traffic volumes, different vehicle arrival patterns, and inefficient traffic signal timings. The simulation study will investigate how these factors affect traffic flow and vehicle delays.

**2. Objectives and Overall Project Plan**

- Study traffic volume during peak and off-peak hours.
- Analyze vehicle arrival and departure patterns.
- Evaluate different traffic signal timing strategies.
- Measure average waiting time, queue length, and vehicle throughput.
- Compare the performance of existing and alternative signal timings.
- Develop and analyze simulation models using collected traffic data.

**Scope:** Consider different vehicle arrival rates, traffic volumes, and signal timing strategies.

 ***Iteration 3: Comprehensive Traffic Management Simulation (High Complexity)***

**1. Problem Formulation**

The major traffic intersection suffers from complex congestion caused by varying traffic volumes, different vehicle types, pedestrian movements, turning traffic, and interactions with nearby intersections. An extensive simulation study is required to evaluate alternative traffic management strategies and improve the overall efficiency of the intersection.

**2. Objectives and Overall Project Plan**

- Analyze traffic patterns during different times of the day.
- Consider different vehicle types, including cars, buses, motorcycles, and heavy vehicles.
- Include pedestrian crossings and turning movements.
- Investigate coordination of traffic signals with nearby intersections.
- Evaluate alternative traffic management strategies, such as adaptive signals and dedicated turning lanes.
- Measure vehicle delays, queue lengths, throughput, fuel consumption, and overall intersection performance.
- Compare different simulation scenarios and recommend the most effective traffic management strategy.
    
**Scope:** Consider multiple vehicle types, pedestrians, nearby intersections, traffic signal coordination, and alternative traffic management strategies.

