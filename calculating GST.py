#Finding GST(Goods Service Tax)
''' Generally GST has two components one which is leveid by the central government(CGST)
and one leveid by the state government(SGST)'''
cp=int(input("Enter the product cost of product:"))#cp=cost of product
CGST=float(input("Enter the tax % imposed by central Government,i.e CGST:"))
SGST=float(input("Enter the tax % imposed by state Government,i.e SGST:"))
total_cost=0
Amount_CGST=((CGST/100)*cp)
Amount_SGST=((SGST/100)*cp)
total_cost=cp+Amount_CGST+Amount_SGST
print(f"Total cost of the product(included GST) is Rs. {total_cost} ")
print("Thank You!")