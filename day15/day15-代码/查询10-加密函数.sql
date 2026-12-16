# 加密函数

# md5 
select md5("abc"); #  900150983cd24fb0d6963f7d28e17f72
select md5("acb"); #  5ff832d9bca8241d653279756f3ccd11
select md5("hello world"); # 5eb63bbbe01eeed093cb22bb8f5acdc3

# sha 

select sha("abc"); # a9993e364706816aba3e25717850c26c9cd0d89d
select sha("acb"); # 6fee74066d6f9452b311669272b91809504534c5
select sha("hello world"); # 2aae6c35c94fcfb415dbe95f408b9ce91ee846ed


# sha2()
select sha2("abc",256); # ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
select sha2("acb",0); # 8e9766083b3bfc2003f791c9853941b0ea035d16379bfec16b72d376e272fa57
#309ecc489c12d6eb4cc40f50c902f2b4d0ed77ee511a7c7a9bcd3ca86d4cd86f989dd35bc5ff499670da34255b45b0cfd# 830e81f605dcf7dc5542e93ae9cd76f
select sha2("hello world",512); # 


