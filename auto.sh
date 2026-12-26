#!/bin/bash

while true; do
echo "		====SOCLi==== 		"
echo "Enter a operation to be performed:"
echo "1 SSH log parser"
echo "2 Firewall log parser"
echo  "q to quit"
read choice 

case "$choice" in
	1)
		echo "your SSH logs are being parsed ..."
		sudo python3 sshlog_parser.py
		break ;;
	2)
		echo "Firewall log parser , comming soon"
		break ;;
	q|Q)
		echo "Bye!"
		exit 0
		;;
	*)
	 echo "invalid option!"
		;;
esac
done 
		
