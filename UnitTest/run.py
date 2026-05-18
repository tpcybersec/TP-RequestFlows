import TP_RequestFlows

TP_RequestFlows.run_flows(r".\TestData\Flows\Gin_Juice_Shop\Rules\View_Order_Details.json", proxy_server={"type":"http", "host":"127.0.0.1", "port":8080})