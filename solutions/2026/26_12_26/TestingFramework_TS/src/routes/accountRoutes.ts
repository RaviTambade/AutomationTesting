import { Router } from "express";
import { dashboard } from "../controllers/accountController";
import { requireAuthentication } from "../middleware/requireAuthentication";

const router = Router();

router.get("/dashboard", requireAuthentication, dashboard);

export default router;
